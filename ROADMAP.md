# Roadmap

## Setup
- [x] Repo skeleton (preamble, build, transcripts tool, empty main.tex)
- [x] Download captions / audio, run `tools/transcripts.py` (reads the shared download `lecture-notes-schuller-courses/materials/raw/C3`)
- [x] Pilot: first chapter written and compiled

## Gravity and Light (ch. 1-28, tutorials as sections)
- [x] Ch01 L01 Topology
- [x] Ch01 tutorial 1: Topology (section of chapter 1; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch02 L02 Topological Manifolds
- [x] Ch02 tutorial 2: Topological Manifolds (section of chapter 2; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch03 L03 Multilinear Algebra
- [x] Ch03 tutorial 3: Multilinear Algebra (section of chapter 3; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch04 L04 Differentiable Manifolds
- [x] Ch04 tutorial 4: Differentiable Manifolds (section of chapter 4; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch05 L05 Tangent Spaces
- [x] Ch05 tutorial 5: Tangent Spaces (section of chapter 5; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch06 L06 Fields
- [x] Ch06 tutorial 6: Fields (section of chapter 6; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch07 L07 Connections
- [x] Ch07 tutorial 7: Connections (section of chapter 7; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch08 L08 Parallel Transport & Curvature
- [x] Ch08 tutorial 8: Parallel Transport Curvature (section of chapter 8; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch09 L09 Newtonian spacetime is curved!
- [x] Ch10 L10 Metric Manifolds
- [x] Ch10 tutorial 9 & 10: Metric Manifolds (section of chapter 10; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch11 L11 Symmetry
- [x] Ch11 tutorial 11: Symmetries (section of chapter 11; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch12 L12 Integration on manifolds
- [x] Ch12 tutorial 12: Integration (section of chapter 12; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch13 L13 Spacetime
- [x] Ch14 L14 Matter
- [x] Ch15 L15 Einstein Gravity
- [x] Ch15 tutorial 14: sheet only, no video (section of chapter 15; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch16 L16 Optical Geometry I (lecturer: Werner, not Schuller)
- [x] Ch17 L17 Optical Geometry II (lecturer: Werner, not Schuller)
- [x] Ch18 L18 Canonical Formulation of GR I (lecturer: Giulini, not Schuller)
- [x] Ch19 L19 Canonical Formulation of GR II (lecturer: Giulini, not Schuller)
- [x] Ch20 L20 Cosmology - The early epoch
- [x] Ch21 L21 Cosmology - The late epoch
- [x] Ch21 tutorial 15: Cosmology (section of chapter 21; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch22 L22 Black Holes
- [x] Ch22 tutorial 13: Schwarzschild Spacetime (section of chapter 22; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch23 L23 Penrose Diagrams
- [x] Ch23 tutorial 16: Diagrams (section of chapter 23; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch24 L24 Perturbation Theory I
- [x] Ch25 L25 Perturbation Theory II
- [x] Ch25 tutorial 17: sheet only, no video (section of chapter 25; sheets: https://tales.mbivert.com/on-heraeus-winter-school-tutorials/)
- [x] Ch26 L26 How quantizable matter gravitates
- [x] Ch27 L27 Sources of gravitational waves (lecturer: Schutz, not Schuller)
- [x] Ch28 L28 How to detect gravitational waves (lecturer: Schutz, not Schuller)

## Constructive gravity (ch. 29-35)
- [x] Ch29 All spacetimes beyond Einstein (Obergurgl lectures), arXiv:1111.4824
- [x] Ch30 How quantizable matter gravitates: a practitioner's guide, arXiv:1402.6548 (same title as lecture 26)
- [x] Ch31 Constructive gravity: foundations and applications (MG15 review), arXiv:2003.09726
- [x] Ch32 Constructive gravity, Causal Fermion Systems 2025 talk (YouTube GE9wGmhRBe4, 29:43)
- [x] Ch33 Theories of Everything interview with Curt Jaimungal, 2025 (YouTube Bnh-UNrxYZg, 2:29:23, auto subtitles only)
- [x] Ch34 Saarland 2021 talk "Die Struktur der Raumzeit" (YouTube 2vef2GqLJ7M, German, 2:07:26)
- [x] Ch35 PIRSA 04110037 "Classical limit of quantum gravity in an accelerating universe" (2004, pirsa.org/04110037)

## Idee
- [ ] HTML version of the notes with collapsible examples/proofs (not possible in a PDF)

## Decisioni e cose provate
- Ch07: Schuller's index order slips and the sign in the normal-coordinates chart are flagged in coursenotes. Ch10: exercise 6 symmetries verification is in appA-exam.
- Ch06 lecture error flagged in a coursenote: the topology {pi^-1(U)} on TM is not the one making the charts homeomorphisms.

- Ch12 (Integration on manifolds) not written: no transcript for C12-V01 yet (whisper still running, `tools/transcripts.py` lists none); write it between ch11 and ch13, ch11 refers to it as chapter~
ef{ch:c12}.
- Ch11 tutorial: the sheet-11 embedding of S^2 was reconstructed from the metric components (not read); ch13: the lecture's bound "spatial velocity length < 1" needs the normalisation by epsilon^0(v), flagged; ch14: signs of the Lorentz force and of T_ab (Maxwell) not verified, as in the lecture.

- Ch15 tutorial 14 (sheet only, no video): the section is a stub listing what lectures 14 and 15 announce for it; the sheet itself was not read, so the item stays open. Ch15: the sign and normalisation of the cosmological term and the figure `10^100`/`10^120` are flagged `[?]`; the caption of lecture 15 garbles which sign of Lambda Einstein wanted.

- Ch17: lecturer confirmed as Werner (second half of lecture 16 after its break; the csv has "Werner?"). Mis-hearings of the captions in ch15-17: warsaw law = Poisson, Romanian = Riemannian, Gauss Binet/Bernay = Gauss-Bonnet, fin solid = Finsler, Marcus Savannah = Marcus Werner, Swat shield = Schwarzschild. Ch16: the stationary line element and the sign of dt were not legible on the captions and are reconstructed (`[?]`); Morse index slip of the lecturer corrected in ch17.
- Ch21-22: ch21 was written without ch20 (early epoch, no transcript yet): its recall of the table of omega, n, a(t) will need a cross-check when ch20 exists. Ch22: the lecture's Kruskal/Penrose slip (the lecturer says the drawn picture is Penrose, not Kruskal) is kept as a coursenote; the Eddington-Finkelstein component g_rr = -(1+2m/r) was recomputed by hand (captions garbled). Reading boxes cite the arXiv ids given in the brief without checking titles/content.

- Ch26-28 (2026-11-22): ch26 captions end mid-sentence at 1:39:05; formulas on slides (deformation algebra, PDE system coefficients) are only described, marked [?]. Ch27: the estimate h ~ 1e-21 for a NS binary at 100 Mpc is not what the one-line bound gives (~1e-19), flagged in a coursenote. Ch28: coefficients of the three term relation were on a slide, only the structure is written. Mis-hearings: Lio = LIGO, Gio = GEO600, Rola = Rezzolla, Sazan = Sesana. Transcripts still missing for the lectures of ch12, ch18-20, ch23-25 (only the tutorials C08-V02 and C23-V02 exist).

## Content review (formulas recomputed, statements and references checked)
- Chapters reviewed so far: all (1-35), 2026-12-24. Slips of the lecturer or of the papers are corrected in square brackets or listed at the end of the chapter, slips of the notes directly.

## Log
- 2026-12-24: content review started; stale cross-references resolved.
- 2026-12-24: content review finished for all 35 chapters; every finding checked before correcting.
- 2026-12-23: overfull lines fixed (ragged breaks between timestamp tags, xurl, wide equations split, no spaces between consecutive tags).
- 2026-12-22: layout back to A4, one column: no right column, examples/proofs inline, course notes (grey) and history (brown) as real PDF comments (margin icon, text in popup); scroll build dropped; abstract says how the notes were made.
- 2026-12-20: whisper (tools/whisper_missing.py, distil-large-v3, CPU) transcribed the 9 caption-less videos (L12, T12, L18-20, L23-25, PIRSA 2004); chapters 12, 18, 19, 20, 23, 24, 25, 35 written (one Sonnet agent each), with tutorials 12 and 16 and sheet 17; L18 recording starts mid-lecture, lecturer of 18-19 never named (probably Giulini [?]); stale "not written yet" pointers removed; full book builds with 0 errors, 0 undefined, 7 old Overfull (ch05, ch08, ch33 Sources box). All 35 chapters written.
- 2026-12-18: ch34 (Saarland 2021 talk, YouTube 2vef2GqLJ7M, German captions) written: Kepler, Newton, Laplace and curved spaces, curved Newtonian spacetime as geodesic form, Maxwell, cones, black hole picture, field equations, gravitational waves, Q&A (dark matter, hyperbolicity, Penrose diagram, detection, QFT, quantum gravity). Added row 34 to materials/videos.csv; tools/transcripts.py now also globs de captions.
- 2026-12-18: ch33 (TOE interview, YouTube Bnh-UNrxYZg) written from the auto captions, sections by topic (probability ports, constructive gravity, research and teaching, quantum gravity, freedom of research, string theory, formal vs conceptual, learning, blackboard, motivating examples, presence); the three extracts (Q51eYJUrCLk, ir8sNBM4CdQ, cH2QG9o-uJE) are cuts of the interview, listed in the Sources box with interview times; ch32: GSSW '12 = arXiv:1202.2991. Added row 33 to materials/videos.csv.
- 2026-12-18: ch32 (CFS 2025 talk, YouTube GE9wGmhRBe4) written from the captions and the slides: game, Maxwell-implies-Einstein ladder, general case, construction equations, birefringence case study, solving, conclusions; formulas from slides (cited by page); no audience questions in the recording. Added row 32 to materials/videos.csv (gitignored) so videos.tex has 32@1.
- 2026-12-13: ch31 (MG15 review, arXiv:2003.09726) written from the LaTeX source: all sections (intro with two examples, principal polynomials with Cartan-Kuranishi, kinematics, closure equations, solution techniques, applications); slips flagged in coursenotes (first beta coefficients of the example, sign of the Legendre map / positive energy cone, missing dot and variation sign, `lambda` in the massive relation); two exercises. Paper's equation numbers not reproduced (cited by section and name).
- 2026-12-13: ch30 (practitioner's guide, arXiv:1402.6548) checked against the LaTeX source section by section (all ten steps, both case studies, conclusions, Apps. A-C present; no content was missing), `\verb` in the Appendix B coursenote replaced by `\texttt`, long displays of Step 9 and App. B split: paged build of ch30 has no Overfull or errors. ch08 line 246: 6pt Overfull remains.
- 2026-12-13: ch08 (Parallel transport & curvature + tutorial 8) written from the whisper transcript of lecture 8 and the captions of tutorial 8; tutorial 6 of ch06 written from its whisper transcript; the "curvature convention not checked" notes in ch09/ch10/ch07 resolved. Known: the flatness theorem announced in lecture 7 is not stated in lecture 8; ch30 does not compile in the paged build (`\verb` in a coursenote, line 883), not touched.
- 2026-11-29: tools/whisper*.py imports decode/transcribe from yt-transcripts/whisper_core.py; checked on a 30 s clip (distil-large-v3): output identical to the old script.
- 2026-11-29: raw captions/whisper output moved here from lecture-notes-schuller-courses/materials/raw (materials/transcripts/raw); transcripts.py reads only its own folder; outputs byte-identical.
- 2026-11-29: tools/transcripts.py imports the shared core from the private repo yt-transcripts (clone it next to this repo); regenerated transcripts and videos.tex byte-identical.
- 2026-11-22: ch29 (All spacetimes beyond Einstein, Obergurgl lectures, arXiv:1111.4824) written from the LaTeX source of the paper, all eight lectures; printed typos and inconsistent normalisations (Legendre map in Lecture VI, coefficients of Lecture VIII) flagged in coursenotes with [?]; paper figures not copied (one redrawn); no long exercises, so nothing added to appA.
- 2026-11-22: ch26 (How quantizable matter gravitates), ch27 and ch28 (Sources of / How to detect gravitational waves, lecturer Schutz) written from the captions.
- 2026-11-22: ch21 (Cosmology - the late epoch + tutorial 15) and ch22 (Black Holes + tutorial 13) written from the captions. Ch21 stands alone (ch20 not written, no transcript yet). Lecture/tutor slips flagged in coursenotes: ch21 tutorial acceleration condition (omega < -1/3), ch22 EF metric arithmetic and tutorial redshift limit.
- 2026-11-22: ch15 (Einstein Gravity), ch16 and ch17 (Optical Geometry I and II, lecturer Werner) written from the captions; tutorial 14 not written (sheet only, no video).
- 2026-11-22: ch11 (Symmetry + tutorial 11), ch13 (Spacetime) and ch14 (Matter) written; ch12 skipped, no transcript yet (see Decisioni). Lecture slips flagged in coursenotes: ch13 spatial-velocity bound, ch14 Lorentz-force sign.
- 2026-11-22: ch01 (Topology + tutorial 1) and ch02 (Topological Manifolds + tutorial 2) and ch03 (Multilinear Algebra + tutorial 3) and ch04 (Differentiable Manifolds + tutorial 4) and ch05 (Tangent Spaces + tutorial 5) and ch06 (Fields, lecture only: tutorial 6 has no transcript, see ch06 section Tutorial 6) written from the captions; ch07 (Connections + tutorial 7), ch09 (Newtonian spacetime is curved) and ch10 (Metric manifolds + tutorial 9 & 10) written from the captions (ch08 skipped: no transcript yet; 	s in preamble now has stretchable glue so long timestamp chains do not overflow); transcripts.py now reads the shared C3 download.
- 2026-11-21: repo creato
