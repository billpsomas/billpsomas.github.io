---
layout: page
permalink: /ravioli/
title: ravioli
description: My Marie Skłodowska-Curie Postdoctoral Fellowship on retrieval-augmented vision-language models for open-vocabulary localization.
nav: true
nav_order: 1
---

**RAVIOLI** — _Retrieval-Augmented VIsion-Language Models for Open-vocabulary LocalizatIon_ — is my [Marie Skłodowska-Curie Postdoctoral Fellowship](https://marie-sklodowska-curie-actions.ec.europa.eu/actions/postdoctoral-fellowships), hosted by the [Visual Recognition Group](https://vrg.fel.cvut.cz/) at the [Czech Technical University in Prague](https://www.cvut.cz/en) and supervised by [Giorgos Tolias](https://cmp.felk.cvut.cz/~toliageo/). It runs from September 2025 to August 2027.

## The problem

Teaching a computer to say _what_ is in a picture is largely a solved problem. Teaching it to say **where** is not.

Modern vision-language models such as CLIP learn from hundreds of millions of image–caption pairs scraped from the web. Because nobody had to label that data by hand, these models recognise an enormous range of things, including things their designers never thought to list — what the field calls _open-vocabulary_ recognition. Ask one whether a photo contains a pelican, and it will tell you.

Ask it to outline the pelican, pixel by pixel, and it struggles. That task — semantic segmentation — is what actually matters in practice. A robot needs to know where the doorway ends and the wall begins. A car needs the boundary between road and pedestrian. A radiologist's assistant needs the outline of the lesion, not merely the news that one is present. Satellite analysts tracking deforestation or flood damage need the shape of the affected area.

The segmentation models that do this well are trained on painstakingly hand-labelled images covering a fixed, closed list of categories. Adding a new category means more labelling. The result is a split in the field: models that recognise almost anything but localise poorly, and models that localise beautifully but only for the few hundred things they were trained on.

## The idea

RAVIOLI's premise is that a model should not have to store all of its knowledge in its own weights.

The alternative is to give it a **memory** it can consult — a store of example image regions, each one paired with a label or description. Faced with a new image, the model looks up regions that resemble what it is seeing and uses them as evidence. This is the same intuition behind retrieval-augmented generation in language models, where a system looks things up instead of trying to have memorised them. Applied to pixels rather than text, it is largely unexplored.

Existing attempts combine the retrieved evidence with the model's own prediction using fixed, hand-designed rules. RAVIOLI's central claim is that this combination should itself be **learned**. The project builds a component called the retrieval-augmented predictor, which takes the model's original prediction, the evidence retrieved from memory, and the spatial layout of the image, and learns how to weigh them against each other.

A learned combination has a practical consequence worth stating plainly: adapting the system to a new domain can become a matter of changing what is in the memory, rather than retraining the model.

## Objectives

**Build the retrieval-augmented predictor.** Design the component that fuses retrieved evidence with the model's own predictions, and work out what the memory should actually store — a trade-off between how much is kept and how compact each entry can be while remaining useful.

**Fill the memory with generated images.** Some concepts are rare, or absent from web-scraped training data altogether. Text-to-image generative models can supply examples of them on demand, so the memory need not be limited to photographs that happen to exist in a dataset.

**Support flexible granularity.** Recognition is not flat. A cat's ear is part of a cat, which is a mammal, which is an animal. The system should segment at whichever level the task calls for, rather than committing to one fixed level of detail.

## Publications

Work published with RAVIOLI's support:

<div class="publications">
  {% bibliography --group_by none --query @*[ravioli=true]* %}
</div>

## Workshop

[RAGU](https://ragu-workshop.github.io/), the 1st Workshop on Retrieval-Augmented Generation and Understanding, is RAVIOLI's workshop. The proposal committed to organizing one in the project's second year, co-located with CVPR, and RAGU was accepted as a half-day workshop at CVPR 2027 in Seattle.

It puts the project's question to the wider field: when should a vision model rely on its parameters, and when should it look things up? The program combines visual understanding and visual generation, with keynotes by Alexei A. Efros, Björn Ommer, Yuki M. Asano, Akari Asai and Sangdoo Yun, spotlight talks, a poster session and an open call for papers.

I am the primary organizer, together with Sara Sarto, Nicola Messina, Xu Zheng, Marcella Cornia, Giorgos Tolias, Gabriela Csurka and Mohamed Elhoseiny. The workshop takes place on June 20 or 21, 2027, with the exact day to be announced.

## Project facts

<table class="project-facts">
  <tbody>
    <tr>
      <td><strong>Acronym</strong></td>
      <td>RAVIOLI</td>
    </tr>
    <tr>
      <td><strong>Full title</strong></td>
      <td>Retrieval-Augmented VIsion-Language Models for Open-vocabulary LocalizatIon</td>
    </tr>
    <tr>
      <td><strong>Grant agreement</strong></td>
      <td><a href="https://cordis.europa.eu/project/id/101205297">101205297</a></td>
    </tr>
    <tr>
      <td><strong>Call</strong></td>
      <td>HORIZON-MSCA-2024-PF-01</td>
    </tr>
    <tr>
      <td><strong>Action</strong></td>
      <td>MSCA Postdoctoral Fellowships &mdash; European Fellowships</td>
    </tr>
    <tr>
      <td><strong>Granting authority</strong></td>
      <td>European Research Executive Agency (REA)</td>
    </tr>
    <tr>
      <td><strong>Host</strong></td>
      <td>Czech Technical University in Prague, Visual Recognition Group</td>
    </tr>
    <tr>
      <td><strong>Supervisor</strong></td>
      <td><a href="https://cmp.felk.cvut.cz/~toliageo/">Giorgos Tolias</a></td>
    </tr>
    <tr>
      <td><strong>Secondment</strong></td>
      <td><a href="https://aimagelab.unimore.it/">AImageLab</a>, University of Modena and Reggio Emilia</td>
    </tr>
    <tr>
      <td><strong>Duration</strong></td>
      <td>1 September 2025 &mdash; 31 August 2027</td>
    </tr>
  </tbody>
</table>

The proposal that won the fellowship, scored 98/100, is available in full: [Part B1]({{ '/assets/pdf/partb1_final.pdf' | relative_url }}).

## Funding

<div class="eu-funding">
  <img
    src="{{ '/assets/img/eu-emblem.jpg' | relative_url }}"
    alt="Flag of the European Union"
    class="eu-emblem"
    width="120"
    height="80"
    loading="lazy"
  />
  <p>
    Funded by the European Union. Views and opinions expressed are however those of the author(s) only and do not
    necessarily reflect those of the European Union or the European Research Executive Agency. Neither the European
    Union nor the granting authority can be held responsible for them.
  </p>
</div>
