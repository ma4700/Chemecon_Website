---
title: Υποστηρικτές
description: Οι εταιρείες και οι φορείς που στηρίζουν το Chemecon και το ChemExpo.
aliases:
  - /partners/
# Each supporter is one file in this folder; none gets a page of its own, and there is no feed.
outputs:
  - html
cascade:
  - build:
      render: never
      list: local
    target:
      kind: page
sections:
  - type: text
    title: Ευχαριστούμε
    body: |
      Οι δράσεις του Chemecon γίνονται χάρη στις χορηγίες, σε χρήμα και σε είδος, εταιρειών και
      φορέων. Οι συνδρομές των μελών μας είναι συμβολικές, οπότε η στήριξή τους κάνει τη διαφορά.
  - type: sponsors
    title: Όσοι μας στηρίζουν
  - type: cta
    background: navy
    title: Γίνετε συνεργάτης μας
    text: Στηρίξτε τις δράσεις μας και γνωρίστε τους χημικούς μηχανικούς του αύριο.
    # The form button appears once partner_form_url is filled in the site settings.
    button_label: Γίνε συνεργάτης
    button_link: partner-form
    button2_label: Γράψτε μας
    button2_link: mailto:info@chemecon.org
---
