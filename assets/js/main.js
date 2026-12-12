/* ==========================================================================
   TECHZEN — Interactions du site (aucune bibliotheque externe)
   - menu mobile et menu deroulant "Services" accessibles (clavier + souris)
   - en-tete compact au defilement
   - apparitions au defilement (respecte prefers-reduced-motion)
   - accordeon FAQ, filtres de services
   - formulaire de devis : validation, envoi via api/contact.php (SMTP),
     repli sur l'ouverture de la messagerie si l'endpoint n'est pas disponible
   ========================================================================== */
(function () {
  'use strict';

  var $ = function (selector, context) { return (context || document).querySelector(selector); };
  var $$ = function (selector, context) { return Array.prototype.slice.call((context || document).querySelectorAll(selector)); };
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Annee courante dans le pied de page */
  $$('[data-year]').forEach(function (node) { node.textContent = String(new Date().getFullYear()); });

  /* En-tete : ombre legerement plus marquee apres defilement */
  var header = $('#site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 12); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* Menu mobile */
  var toggle = $('.nav-toggle');
  var nav = $('#primary-nav');
  if (toggle && nav) {
    var setOpen = function (open) {
      nav.classList.toggle('is-open', open);
      document.body.classList.toggle('nav-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
    };
    toggle.addEventListener('click', function () { setOpen(!nav.classList.contains('is-open')); });
    $$('a', nav).forEach(function (link) { link.addEventListener('click', function () { setOpen(false); }); });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && nav.classList.contains('is-open')) { setOpen(false); toggle.focus(); }
    });
    window.addEventListener('resize', function () { if (window.innerWidth > 900) { setOpen(false); } });
  }

  /* Menu deroulant "Services" : clic, survol (desktop) et clavier */
  var dropdown = $('[data-nav-dropdown]');
  if (dropdown) {
    var dropToggle = $('[data-dropdown-toggle]', dropdown);
    var menu = $('[data-dropdown-menu]', dropdown);
    var hoverCapable = window.matchMedia && window.matchMedia('(min-width: 901px) and (hover: hover)');

    var setDropdown = function (open) {
      menu.hidden = !open;
      dropdown.classList.toggle('is-open', open);
      dropToggle.setAttribute('aria-expanded', String(open));
      dropToggle.setAttribute('aria-label', open ? 'Masquer la liste des services' : 'Afficher la liste des services');
    };

    dropToggle.addEventListener('click', function (event) {
      event.stopPropagation();
      setDropdown(menu.hidden);
    });

    dropdown.addEventListener('mouseenter', function () {
      if (hoverCapable && hoverCapable.matches) { setDropdown(true); }
    });
    dropdown.addEventListener('mouseleave', function () {
      if (hoverCapable && hoverCapable.matches) { setDropdown(false); }
    });
    dropdown.addEventListener('focusout', function (event) {
      if (!dropdown.contains(event.relatedTarget)) { setDropdown(false); }
    });
    document.addEventListener('click', function (event) {
      if (!dropdown.contains(event.target)) { setDropdown(false); }
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && !menu.hidden) { setDropdown(false); dropToggle.focus(); }
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth <= 900) { setDropdown(false); }
    });
  }

  /* Apparition progressive des blocs (classe ajoutee par JS : le site reste
     parfaitement lisible si JavaScript est desactive) */
  if (!reduceMotion && 'IntersectionObserver' in window) {
    var targets = $$('.service-card, .pillar, .step, .deliverable, .timeline__item, .faq__item, .aside-card, .check-list, .form-card, .contact-info');
    targets.forEach(function (node) { node.classList.add('reveal'); });
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });
    targets.forEach(function (node) { observer.observe(node); });
  }

  /* FAQ : une seule question ouverte a la fois par groupe */
  $$('[data-accordion]').forEach(function (group) {
    $$('details', group).forEach(function (item) {
      item.addEventListener('toggle', function () {
        if (!item.open) { return; }
        $$('details', group).forEach(function (other) { if (other !== item) { other.open = false; } });
      });
    });
  });

  /* Filtres de la page Services */
  var filters = $$('[data-filter]');
  var grid = $('[data-service-grid]');
  var empty = $('[data-filter-empty]');
  if (filters.length && grid) {
    filters.forEach(function (button) {
      button.addEventListener('click', function () {
        var wanted = button.getAttribute('data-filter');
        filters.forEach(function (other) {
          var active = other === button;
          other.classList.toggle('is-active', active);
          other.setAttribute('aria-pressed', String(active));
        });
        var visible = 0;
        $$('.service-card', grid).forEach(function (card) {
          var show = wanted === 'all' || card.getAttribute('data-category') === wanted;
          card.hidden = !show;
          if (show) { visible += 1; }
        });
        if (empty) { empty.hidden = visible !== 0; }
      });
    });
  }

  /* Formulaire de devis
     ---------------------------------------------------------------------
     En production : POST JSON vers api/contact.php, qui envoie le message
     par SMTP authentifie a mysupport@techzen.ci (voir deploy/README.md).
     Si l'endpoint n'est pas disponible (aperçu statique, maintenance),
     on propose un repli honnete : ouvrir un e-mail pref rempli.           */
  var form = $('#devis-form');
  if (form) {
    var feedback = $('#form-feedback');
    var button = form.querySelector('button[type="submit"]');
    var endpoint = form.getAttribute('data-endpoint') || 'api/contact.php';
    var recipient = form.getAttribute('data-email') || 'mysupport@techzen.ci';
    var buttonLabel = button ? button.innerHTML : '';

    var escapeHtml = function (value) {
      var node = document.createElement('div');
      node.textContent = String(value);
      return node.innerHTML;
    };

    var clearErrors = function () {
      $$('.field__error', form).forEach(function (node) { node.textContent = ''; });
      $$('[aria-invalid]', form).forEach(function (node) { node.removeAttribute('aria-invalid'); });
    };

    var setError = function (name, message) {
      var slot = form.querySelector('[data-error-for="' + name + '"]');
      var input = form.elements[name];
      if (slot) { slot.textContent = message; }
      if (input) { input.setAttribute('aria-invalid', 'true'); }
      return input;
    };

    var showFeedback = function (html, tone) {
      feedback.className = 'form__feedback' + (tone ? ' form__feedback--' + tone : '');
      feedback.innerHTML = html;
      feedback.hidden = false;
      feedback.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'center' });
    };

    var restoreButton = function () {
      if (!button) { return; }
      button.disabled = false;
      button.removeAttribute('aria-busy');
      button.innerHTML = buttonLabel;
    };

    var mailtoLink = function (p) {
      var subject = 'Demande de devis — ' + p.service;
      var body = [
        'Bonjour,',
        '',
        'Je souhaite échanger avec TECHZEN au sujet du projet suivant :',
        '',
        p.message,
        '',
        '— Coordonnées —',
        'Nom : ' + p.nom,
        'Entreprise : ' + (p.entreprise || 'Non précisée'),
        'E-mail : ' + p.email,
        'Téléphone : ' + (p.telephone || 'Non précisé'),
        'Prestation : ' + p.service,
        '',
        'Message préparé depuis le site TECHZEN.'
      ].join('\n');
      return 'mailto:' + recipient + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    };

    var fallback = function (p, reason) {
      var intro = reason
        ? '<strong>L’envoi direct n’a pas abouti.</strong> ' + escapeHtml(reason) + ' Vous pouvez tout de même nous écrire avec le bouton ci-dessous.'
        : '<strong>Le service d’envoi du site n’est pas actif sur cet aperçu.</strong> Vous pouvez nous écrire directement avec le bouton ci-dessous.';
      showFeedback(
        intro +
        '<br><a class="btn btn--primary" href="' + mailtoLink(p) + '">Ouvrir ma messagerie</a>' +
        '<br><small>Sinon, écrivez à ' + escapeHtml(recipient) + '.</small>',
        'fallback'
      );
    };

    form.addEventListener('submit', function (event) {
      event.preventDefault();
      clearErrors();

      /* Champ piege anti-spam : un bot le remplit, un humain ne le voit pas */
      if (form.elements.website && form.elements.website.value) { return; }

      var data = new FormData(form);
      var nom = String(data.get('nom') || '').trim();
      var email = String(data.get('email') || '').trim();
      var message = String(data.get('message') || '').trim();
      var consent = Boolean(data.get('consent'));
      var firstInvalid = null;

      if (nom.length < 2) { firstInvalid = setError('nom', 'Indiquez votre nom et prénom.') || firstInvalid; }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { firstInvalid = setError('email', 'Indiquez une adresse e-mail valide.') || firstInvalid; }
      if (message.length < 15) { firstInvalid = setError('message', 'Décrivez votre projet en quelques mots (15 caractères minimum).') || firstInvalid; }
      if (!consent) { firstInvalid = setError('consent', 'Votre accord est nécessaire pour vous répondre.') || firstInvalid; }

      if (firstInvalid) {
        feedback.hidden = true;
        firstInvalid.focus();
        return;
      }

      var payload = {
        nom: nom,
        entreprise: String(data.get('entreprise') || '').trim(),
        email: email,
        telephone: String(data.get('telephone') || '').trim(),
        service: String(data.get('service') || 'Non précisé'),
        message: message,
        consent: consent,
        website: String(form.elements.website ? form.elements.website.value : '')
      };

      feedback.hidden = true;
      if (button) {
        button.disabled = true;
        button.setAttribute('aria-busy', 'true');
        button.innerHTML = 'Envoi en cours…';
      }

      var controller = typeof AbortController !== 'undefined' ? new AbortController() : null;
      var options = {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        credentials: 'same-origin',
        body: JSON.stringify(payload)
      };
      if (controller) { options.signal = controller.signal; }
      var timer = window.setTimeout(function () { if (controller) { controller.abort(); } }, 12000);

      fetch(endpoint, options)
        .then(function (response) {
          var type = response.headers.get('content-type') || '';
          if (!response.ok || type.indexOf('application/json') === -1) { throw new Error('endpoint indisponible'); }
          return response.json();
        })
        .then(function (result) {
          window.clearTimeout(timer);
          restoreButton();
          if (!result || result.ok !== true) {
            fallback(payload, result && result.error ? result.error : null);
            return;
          }
          form.reset();
          showFeedback(
            '<strong>Votre demande a bien été envoyée.</strong> Nous vous répondrons à l’adresse ' +
            escapeHtml(payload.email) + '.', 'success'
          );
        })
        .catch(function () {
          window.clearTimeout(timer);
          restoreButton();
          fallback(payload, null);
        });
    });
  }
})();
