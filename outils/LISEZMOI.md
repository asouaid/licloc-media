# Gabarits vidéo LICLOC
- NOIR : noirbase.py (commun) + un fichier de scènes par vidéo (render_loyer70.py, render_assurance.py, render_dpe_vote.py, render_levier.py, render_impayes.py, render_negociation.py, render_ira.py, render_duree_credit.py, render_compromis.py, render_decennale.py, render_diagnostics.py, render_fonds_travaux.py, render_mobilier.py, render_frais_agence.py, render_dossier_locataire.py). `AUDIO=<durée> THEME=a|b python3 render_x.py sortie.mp4` (ou `stills t1 t2…`). Polices : npm pack @fontsource/oswald @fontsource/source-serif-4 @fontsource/jetbrains-mono → /home/claude/fonts/use/.
- INTÉRIEUR : pipeline-cartoon-v6-interieur.tgz (ep_int.html scene=bureau, specs.py SPK='HM', gen.py, split2.py, rw6.js, comp.py ; three@0.169.0, @fontsource/poppins).
- INTÉRIEUR, variante « peinture » : pipeline-cartoon-v6b-peinture.tgz (accessoires paint, paintr, wall ; murs qui changent de couleur).
- INTÉRIEUR, variante « animaux » : pipeline-cartoon-v6c-animaux.tgz (accessoires dog, cat ; wh.py = transcription faster-whisper pour repérer les ajouts parasites de Victor).
- INTÉRIEUR, variante « fumée » : pipeline-cartoon-v6d-fumee.tgz (accessoires smoke = détecteur, fire = flamme ; base v6c).
- EXTÉRIEUR : pipeline-cartoon-v5-scenes.tgz (ep6.html, SPK='HFM').
- EXTÉRIEUR, variante « hiver » : pipeline-cartoon-v5b-hiver.tgz (accessoire flake ; décors neige/parc/rue2 inclus).
- EXTÉRIEUR, variante « mairie » : pipeline-cartoon-v5c-mairie.tgz (accessoire hall = mairie avec drapeau, décor rue3 sans vendeuse, cadrage Victor remonté et sous-titres 2 lignes max sous les personnages : version à réutiliser).
- Voix : tts_elevenlabs.py.
Procédure complète : fichiers du projet Claude LICLOC, `marketing/PROCEDURE-video-du-jour.md`.
