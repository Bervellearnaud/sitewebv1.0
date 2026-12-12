/* ==========================================================================
   TECHZEN — Interactions du site (aucune bibliotheque externe)
   - menu mobile accessible
   - en-tete compact au defilement
   - apparitions au defilement (respecte prefers-reduced-motion)
   - accordeon FAQ, filtres de services
   - validation du formulaire + preparation d'un e-mail (pas de backend)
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
     Version statique : aucune donnee n'est envoyee a un serveur. Le script
     valide les champs puis prepare un e-mail dans la messagerie du visiteur.
     Pour un vrai envoi, remplacer ce bloc par un appel fetch() vers votre
     endpoint (hebergeur, service de formulaire ou fonction serverless).     */
  var form = $('#devis-form');
  if (form) {
    var feedback = $('#form-feedback');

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
      var service = String(data.get('service') || 'Non précisé');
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

      var subject = 'Demande de devis — ' + service;
      var body = [
        'Bonjour,',
        '',
        'Je souhaite échanger avec TECHZEN au sujet du projet suivant :',
        '',
        message,
        '',
        '— Coordonnées —',
        'Nom : ' + nom,
        'Entreprise : ' + (String(data.get('entreprise') || '').trim() || 'Non précisée'),
        'E-mail : ' + email,
        'Téléphone : ' + (String(data.get('telephone') || '').trim() || 'Non précisé'),
        'Prestation : ' + service,
        '',
        'Message envoyé depuis le site TECHZEN.'
      ].join('\n');

      var mailto = 'mailto:' + (form.getAttribute('data-email') || 'contact@techzen.ci') +
        '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);

      feedback.innerHTML = '<strong>Votre message est prêt.</strong> Cliquez sur le bouton ci-dessous pour l’ouvrir dans votre messagerie, puis envoyez-le. ' +
        '<br><a class="btn btn--primary" href="' + mailto + '">Ouvrir ma messagerie</a>' +
        '<br><small>Si rien ne se passe, écrivez directement à ' + (form.getAttribute('data-email') || 'contact@techzen.ci') + '.</small>';
      feedback.hidden = false;
      feedback.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'center' });
    });
  }
})();
