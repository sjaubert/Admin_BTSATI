# CLAUDE.md

## Contexte

Formateur : **Stéphane Jaubert** | Structure : **Pole Formation UIMM CVDL**
Domaine : BTS ATI (RNCP 37561) - Organisation Industrielle & Lean Six Sigma
Voies : Apprentissage + Formation Continue | Blocs BC01-BC05 / Unites U1-U9

---

## Sources d'autorite (lire a la demande, pas systematiquement)

- `.claude/CLAUDE.md` : role detaille, directives de reponse
- `feuille_de_route_bts_ati_blocs.md` : capacites C1-C8, blocs, examens
- `emploi_du_temps_hybride.md` : planning apprentis + FC
- `parcours_pedagogique_bc0*.md` : parcours par bloc
- `GEMINI.md` : memoire strategique pedagogique
- `5011-referentiel-bts-ati.pdf` : referentiel officiel (lire via pdftotext, pas Read)

Ne lire ces fichiers que si la tache le necessite explicitement.

---

## Pipeline documentaire

`*.md` (sources canoniques) -> Pandoc -> `*.docx` (diffusion)
Ne jamais editer les `.docx` directement. Logo : `.claude/logo_uimm_placeholder.jpg`

---

## Agenda thematique

Lundi BC01/BC02 | Mardi BC04 | Jeudi BC03 | Vendredi BC05

---

## Contraintes

- Projet U7 : plafond 100 heures (Net-Ypareo)
- Certification par BC independants | Conformite JO 2024

---

## Style

Francais professionnel, ton formateur bienveillant et rigoureux.
Pas d'emoji. Pas de tiret cadrant. Termes techniques en gras a la 1re occurrence.
Tableaux pour comparaisons. Separateurs `---` entre grandes sections.

---

## Directives d'economie de tokens

**Comportements attendus par defaut :**

- Repondre de facon concise ; eviter les reformulations et les recapitulatifs en fin de reponse
- Ne lire un fichier que s'il est directement utile a la tache en cours ; privilegier `@fichier` plutot qu'une recherche large
- Pour les PDF : utiliser `pdftotext` plutot que Read sauf si l'analyse d'image est explicitement demandee
- Ne charger aucun MCP ou outil supplementaire sans demande explicite
- Formuler les requetes comme des specifications (chemin, composant cible, entree/sortie attendue)
- Pour les taches mecaniques ou paralleles, deleguer a un sous-agent avec un modele adapte (Haiku pour la mise en forme, Sonnet pour la recherche)
- Utiliser `/compact` si le contexte depasse 50% avant compaction automatique
- Utiliser `/clear` entre deux taches sans lien

**Effort par defaut : `medium`**
Passer a `high` uniquement pour de la conception pedagogique complexe ou un dilemme de structuration.
