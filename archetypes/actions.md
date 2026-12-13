---
# An action / post (see docs/guide/draseis.md).
title: "{{ replace .File.ContentBaseName "-" " " | title }}"
date: {{ .Date }}
# The day it happens (YYYY-MM-DD). While it is in the future the action counts as upcoming.
event_date: ""
# Last day, only for events over several days.
event_end: ""
# One category key: seminars, visits, networking-events, chemdays, podcast (or one added later).
categories: ""
cover: ""
cover_alt: ""
summary: ""
gallery: []
# Optional link, e.g. a registration form or the podcast episode.
external_link: ""
---
