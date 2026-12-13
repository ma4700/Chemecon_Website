---
title: Η ομάδα
description: Οι εθελοντές που κάνουν το Chemecon, ανά ομάδα, και οι alumni μας ανά χρονιά.
aliases:
  - /about/team/
# Each member is one file in this folder; none gets a page of its own, and there is no feed
# (index.xml), so names don't linger in feed readers after someone is removed.
outputs:
  - html
cascade:
  - build:
      render: never
      list: local
    target:
      kind: page
sections:
  - type: hero
    title: Η ομάδα
    subtitle: Πάνω από πενήντα εθελοντές, από τα πρώτα έτη μέχρι το διδακτορικό, που κάνουν το Chemecon.
    image: /uploads/placeholders/placeholder-hero-team.jpg
    alt: Προσωρινή εικόνα στη θέση της φωτογραφίας της ομάδας
    overlay: dark
    height: half
  - type: text
    title: Πώς δουλεύουμε
    body: |
      Η ομάδα χωρίζεται σε μικρότερες ομάδες (Marketing, Actions, Operations, Fundraising), που
      συντονίζουν οι General Coordinators και οι Coordinators. Όλοι συμμετέχουμε εθελοντικά.
  - type: team
    show: current
    title: Η ομάδα της χρονιάς
  - type: team
    show: alumni
    background: cream
    title: Alumni
    intro: Όσοι πέρασαν από την ομάδα τα προηγούμενα χρόνια.
  - type: cta
    background: red
    title: Γίνε εθελοντής
    text: Νέα μέλη μπαίνουν στην ομάδα μέσα από το Volunteer Call.
    button_label: Γίνε μέλος
    button_link: /join/
---
