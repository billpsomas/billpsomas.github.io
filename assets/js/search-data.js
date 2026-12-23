// get the ninja-keys element
const ninja = document.querySelector('ninja-keys');

// add the home and posts menu items
ninja.data = [{
    id: "nav-about",
    title: "about",
    section: "Navigation",
    handler: () => {
      window.location.href = "/";
    },
  },{id: "nav-ravioli",
          title: "ravioli",
          description: "My Marie Skłodowska-Curie Postdoctoral Fellowship on retrieval-augmented vision-language models for open-vocabulary localization.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/ravioli/";
          },
        },{id: "nav-news",
          title: "news",
          description: "",
          section: "Navigation",
          handler: () => {
            window.location.href = "/news/";
          },
        },{id: "nav-publications",
          title: "publications",
          description: "publications by categories in reversed chronological order.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/publications/";
          },
        },{id: "nav-teaching",
          title: "teaching",
          description: "Graduate courses I teach on Computer Vision, Deep Learning, and Earth Observation.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/teaching/";
          },
        },{id: "nav-repositories",
          title: "repositories",
          description: "Datasets and code released alongside my papers.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/repositories/";
          },
        },{id: "nav-cv",
          title: "CV",
          description: "Overview of my background and research experience.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/cv/";
          },
        },{id: "news-phd-defense-complete",
          title: 'PhD Defense Complete 🎉',
          description: "I successfully defended my PhD dissertation.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_1/";
            },},{id: "news-awarded-msca-postdoctoral-fellowship",
          title: 'Awarded MSCA Postdoctoral Fellowship 🎉',
          description: "Awarded MSCA Postdoctoral Fellowship with score 98/100.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_2/";
            },},{id: "news-joining-the-good-ai-lab",
          title: 'Joining The Good AI Lab',
          description: "I joined The Good AI Lab, an independent lab working on AI research for social good.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_7/";
            },},{id: "news-accepted-to-neurips-2025-instance-level-composed-image-retrieval",
          title: 'Accepted to NeurIPS 2025 — Instance-Level Composed Image Retrieval 🎉',
          description: "Our paper accepted to NeurIPS 2025. Code and preprint available.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_3/";
            },},{id: "news-accepted-to-iclr-2026-revisiting-attentive-probing-through-the-lens-of-efficiency",
          title: 'Accepted to ICLR 2026 — Revisiting Attentive Probing Through the Lens of Efficiency...',
          description: "Our paper accepted to ICLR 2026. Code and preprint available.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_4/";
            },},{id: "news-presenting-at-cvww-2026",
          title: 'Presenting at CVWW 2026',
          description: "I presented at the Computer Vision Winter Workshop 2026 in Prague.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_8/";
            },},{id: "news-visual-search-techniques-at-the-ctu-open-day-2026",
          title: 'Visual Search Techniques at the CTU Open Day 2026',
          description: "I presented Visual Search Techniques at the CTU Open Day 2026.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_9/";
            },},{id: "news-accepted-to-cvpr-2026-retrieve-and-segment",
          title: 'Accepted to CVPR 2026 — Retrieve and Segment 🎉',
          description: "Our paper accepted to CVPR 2026. Code and preprint available.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_5/";
            },},{id: "news-elected-member-of-the-ellis-society",
          title: 'Elected Member of the ELLIS Society 🎉',
          description: "I became a member of the ELLIS Society.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_19/";
            },},{id: "news-invited-talk-at-gmum-jagiellonian-university",
          title: 'Invited Talk at GMUM, Jagiellonian University',
          description: "I gave an invited talk at the GMUM machine learning group in Kraków.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_10/";
            },},{id: "news-cv4good-workshop-accepted-at-eccv-2026",
          title: 'CV4GOOD Workshop Accepted at ECCV 2026',
          description: "CV4GOOD, a workshop on computer vision for humanitarian action, was accepted at ECCV 2026. I am on the organizing committee.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_11/";
            },},{id: "news-accepted-to-eccv-2026-reglue-your-latents",
          title: 'Accepted to ECCV 2026 — REGLUE Your Latents 🎉',
          description: "Our paper accepted to ECCV 2026. Code and preprint available.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_6/";
            },},{id: "news-retrieve-and-segment-accepted-as-an-oral-at-greeks-in-ai",
          title: 'Retrieve and Segment Accepted as an Oral at Greeks in AI',
          description: "Our CVPR 2026 paper Retrieve and Segment was accepted as an oral at Greeks in AI.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_12/";
            },},{id: "news-most-popular-spotlight-presentation-award-at-greeks-in-ai",
          title: 'Most Popular Spotlight Presentation Award at Greeks in AI 🎉',
          description: "Retrieve and Segment won the 1st Most Popular Spotlight Presentation Award at Greeks in AI.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_13/";
            },},{id: "news-publicity-chair-and-volunteers-chair-at-greeks-in-ai-2026",
          title: 'Publicity Chair and Volunteers Chair at Greeks in AI 2026',
          description: "I served as Publicity Chair and Volunteers Chair at the Greeks in AI 2026 symposium.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_16/";
            },},{id: "news-outstanding-reviewer-at-eccv-2026",
          title: 'Outstanding Reviewer at ECCV 2026',
          description: "I was recognized as an Outstanding Reviewer at ECCV 2026.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_14/";
            },},{id: "news-organizing-cv4good-at-eccv-2026",
          title: 'Organizing CV4GOOD at ECCV 2026',
          description: "I was an organizer of CV4GOOD, the Computer Vision for Humanitarian Action workshop at ECCV 2026.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_18/";
            },},{id: "news-area-chair-at-iclr-2027",
          title: 'Area Chair at ICLR 2027 🎉',
          description: "I was invited to serve as an Area Chair at ICLR 2027.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_15/";
            },},{id: "news-evaluator-for-the-ellis-phd-program",
          title: 'Evaluator for the ELLIS PhD Program',
          description: "I was invited to serve as an Evaluator for the ELLIS PhD Program 2026-2027 recruiting round.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_20/";
            },},{id: "news-area-chair-at-icml-2027",
          title: 'Area Chair at ICML 2027 🎉',
          description: "I was invited to serve as an Area Chair at ICML 2027.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_17/";
            },},{id: "news-research-visit-at-aimagelab-unimore",
          title: 'Research Visit at AImageLab, UNIMORE',
          description: "I started a one-month MSCA secondment at AImageLab, University of Modena and Reggio Emilia.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_21/";
            },},{id: "news-seminar-at-the-modena-ellis-unit",
          title: 'Seminar at the Modena ELLIS Unit',
          description: "I gave the opening seminar of the Modena ELLIS Unit seminar series, on ranking images, masks and changes with vision-language models.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_22/";
            },},{id: "news-accepted-to-iclr-2027-global-average-precision-for-representation-learning",
          title: 'Accepted to ICLR 2027 — Global Average Precision for Representation Learning 🎉',
          description: "Our paper on global average precision as a training loss has been accepted to ICLR 2027.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_23/";
            },},{id: "news-cegis-workshop-accepted-at-cvpr-2027",
          title: 'CEGIS Workshop Accepted at CVPR 2027',
          description: "CEGIS, the 3rd Workshop on Critical Evaluation of Generative Models and their Impact on Society, was accepted at CVPR 2027. I am on the organizing committee.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_24/";
            },},{id: "news-ragu-workshop-accepted-at-cvpr-2027",
          title: 'RAGU Workshop Accepted at CVPR 2027 🎉',
          description: "RAGU, the 1st Workshop on Retrieval-Augmented Generation and Understanding, was accepted at CVPR 2027. I am the primary organizer.",
          section: "News",handler: () => {
              window.location.href = "/news/announcement_25/";
            },},{id: "teachings-advanced-deep-learning",
          title: 'Advanced Deep Learning',
          description: "Advanced Deep Learning (BEV033DLA) covers the algorithmic and theoretical foundations of deep neural networks, in the Open Informatics master’s program at CTU in Prague.",
          section: "Teachings",handler: () => {
              window.location.href = "/teachings/advanced-deep-learning-ctu/";
            },},{id: "teachings-advanced-methods-of-remote-sensing",
          title: 'Advanced Methods of Remote Sensing',
          description: "Deep Learning and Computer Vision for Remote Sensing and Earth Observation data, taught across five master&#39;s programs at NTUA.",
          section: "Teachings",handler: () => {
              window.location.href = "/teachings/advanced-methods-of-remote-sensing/";
            },},{id: "teachings-computer-vision",
          title: 'Computer Vision',
          description: "Learning visual representations for matching, retrieval, classification, and detection, in the MSc Data Science and Information Technologies at NKUA.",
          section: "Teachings",handler: () => {
              window.location.href = "/teachings/computer-vision-dsit/";
            },},{
        id: 'social-cv',
        title: 'CV',
        section: 'Socials',
        handler: () => {
          window.open("/assets/pdf/cv_bill_psomas.pdf", "_blank");
        },
      },{
        id: 'social-email',
        title: 'email',
        section: 'Socials',
        handler: () => {
          window.open("mailto:%76%61%73%69%6C%65%69%6F%73.%70%73%6F%6D%61%73@%66%65%6C.%63%76%75%74.%63%7A", "_blank");
        },
      },{
        id: 'social-scholar',
        title: 'Google Scholar',
        section: 'Socials',
        handler: () => {
          window.open("https://scholar.google.com/citations?user=qiDVfC4AAAAJ", "_blank");
        },
      },{
        id: 'social-whatsapp',
        title: 'whatsapp',
        section: 'Socials',
        handler: () => {
          window.open("https://wa.me/306984700077", "_blank");
        },
      },{
        id: 'social-github',
        title: 'GitHub',
        section: 'Socials',
        handler: () => {
          window.open("https://github.com/billpsomas", "_blank");
        },
      },{
        id: 'social-linkedin',
        title: 'LinkedIn',
        section: 'Socials',
        handler: () => {
          window.open("https://www.linkedin.com/in/bill-psomas", "_blank");
        },
      },{
        id: 'social-x',
        title: 'X',
        section: 'Socials',
        handler: () => {
          window.open("https://twitter.com/bill_psomas", "_blank");
        },
      },{
        id: 'social-bluesky',
        title: 'Bluesky',
        section: 'Socials',
        handler: () => {
          window.open("https://bsky.app/profile/billpsomas.bsky.social", "_blank");
        },
      },{
        id: 'social-orcid',
        title: 'ORCID',
        section: 'Socials',
        handler: () => {
          window.open("https://orcid.org/0000-0001-5381-0312", "_blank");
        },
      },{
      id: 'light-theme',
      title: 'Change theme to light',
      description: 'Change the theme of the site to Light',
      section: 'Theme',
      handler: () => {
        setThemeSetting("light");
      },
    },
    {
      id: 'dark-theme',
      title: 'Change theme to dark',
      description: 'Change the theme of the site to Dark',
      section: 'Theme',
      handler: () => {
        setThemeSetting("dark");
      },
    },
    {
      id: 'system-theme',
      title: 'Use system default theme',
      description: 'Change the theme of the site to System Default',
      section: 'Theme',
      handler: () => {
        setThemeSetting("system");
      },
    },];
