---
layout: page
permalink: /repositories/
title: repositories
description: Code released alongside my papers.
nav: true
nav_order: 4
---

<div class="repo-grid">
  {% for repo in site.data.repositories.repos %}
    {% include repository/repo_card.liquid repo=repo %}
  {% endfor %}
</div>
