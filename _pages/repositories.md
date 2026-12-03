---
layout: page
permalink: /repositories/
title: repositories
description: Datasets and code released alongside my papers.
nav: true
nav_order: 5
---

{% if site.data.repositories.datasets %}

<h2 class="repo-section-title">Datasets</h2>

<div class="repo-grid">
  {% for dataset in site.data.repositories.datasets %}
    {% include repository/dataset_card.liquid dataset=dataset %}
  {% endfor %}
</div>
{% endif %}

<h2 class="repo-section-title">Code</h2>

<div class="repo-grid">
  {% for repo in site.data.repositories.repos %}
    {% include repository/repo_card.liquid repo=repo %}
  {% endfor %}
</div>
