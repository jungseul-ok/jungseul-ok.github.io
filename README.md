# Jungseul Ok · POSTECH

Open index.html directly in a browser. No dependencies, network access or build is needed for the preview. The page is ready for a GitHub Pages branch deployment from main, /(root). Nothing has been published.

## Editing

- publications.json contains one record per listing. Use a unique numeric id, a venue including a four-digit year and a topics array (agent, physical, security, human, foundations). Multiple tags are allowed. An empty array lists the entry only under All. Apply physical only to papers reporting experiments with real or simulated robots. The title points to url. Optional extra links are pairs of label and URL.
- Set image to a relative path, e.g. images/experiment.webp, and supply alt text to replace a schematic. Keep the interactive figure for paper 39 unless you also remove its slider in build.py.
- profile.json contains the people and background lists. Edit template.html for the introduction, styling and browser behavior. figures.py draws illustrative diagrams.
- Run python3 build.py with Python 3.10 or later and commit index.html together with your changes. The Python standard library is sufficient.

## Review before publishing

The bibliography and people lists were transcribed from https://sites.google.com/view/jungseulok on 2026-12-20. Conference, journal and invited versions are separate records. The 89 entries include an invited presentation of a conference paper. Check current affiliations, author spellings and external destinations before launch. Research descriptions and topic assignments are editorial drafts based on the public listings. The drawings are illustrative and some share templates. The rising-bandit curves use synthetic data. No experimental results are implied.

