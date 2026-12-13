# Linear Algebra — Gilbert Strang

Open **index.html** in your browser. It is a single standalone study page containing all 35 videos in MIT OpenCourseWare's original 18.06 lecture gallery (Lectures 1–34 plus 24b).

- Official English caption wording, preserved in full and in order; only whitespace is reflowed in the reader.
- Search all 35 lectures and transcripts plus the full text of all 34 reading editions. Select **Open book match** to jump to the highlighted passage.
- In a book, press Enter or Shift+Enter to step through matches, including closed transcripts. **Search all books** carries the phrase back to the course search. After rebuilding a book, run `python3 scripts/build_page.py` to refresh the embedded course index.
- Select **▶ Play section** beside a book section’s time range to watch that part inline. Playback pauses at the end. **Replay** restarts the section. The YouTube link opens the full lecture at the same starting time.
- When opened directly, books try the local file `sources/lecture-N.mp4` first. Hosted books and books missing the local file stream the course video online.
- Select timestamps to seek the original video. Optional “Follow video” scrolls the transcript during playback.
- Reading view, print layout, lecture navigation, and progress saved in your browser.
- Embedded transcripts and thumbnail images work offline. Videos and original source links need an internet connection.

The captions are reproduced as MIT publishes them, including any original transcription errors or omissions. The video contains the blackboard notation. This edition adds navigation and presentation, without adding or rewriting lecture explanations.

For a local server, run:

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Lecture 1 reading edition

Open **lecture-1-book.html** for the separate book-style tutorial: nine sections, eight recreated mathematical figures, typeset equations, worked explanations, and the complete original transcript. It includes seven original board reference frames for comparison. All diagrams, images, text, and scripts are embedded, so the reading edition works offline.

The transcript is preserved verbatim and partitioned by topic. Study explanations and figure captions are editorial. The singular-case drawing illustrates the spoken discussion; the other figures reconstruct board mathematics. The nine-dimensional precision note is explicitly identified as editorial.

To regenerate the book from the retained sources:

```sh
python3 scripts/draw_lecture1_figures.py
python3 scripts/build_lecture1_book.py
```

The editable template is `web/lecture-1-book.html`; study text and chapter boundaries are in `scripts/build_lecture1_book.py`. The figure sources and provenance manifest are in `book/lecture-1/`.

## Source and attribution

Gilbert Strang. **18.06 Linear Algebra.** Spring 2010. Massachusetts Institute of Technology: MIT OpenCourseWare.

- [Original course](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)
- [Original lecture gallery](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/video_galleries/video-lectures/)
- [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

MIT identifies these lectures as recordings from Fall 1999. This independent study edition adapts presentation and retains caption wording. It is not affiliated with or endorsed by MIT. The adapted edition is distributed under CC BY-NC-SA 4.0, for noncommercial use with attribution and share alike.

`sources/` retains the original lecture pages and VTT captions. `course.json` records source URLs, cue timings, and SHA-256 checksums. The original video URLs are the download links provided on the MIT lecture pages; YouTube links provide an alternative player.

Downloaded MP4 videos remain local and are excluded from Git. The repository retains the original board reference frames and their timestamps; each reading edition embeds its figures, frames, and transcript for offline use.

## Rebuild and verify

Only the Python standard library is needed:

```sh
python3 scripts/fetch_lectures.py
python3 scripts/build_page.py
python3 scripts/verify_content.py
```

The fetch step uses cached source files when present. The editable page template is `web/tutorial.html`.
# linear_algebra

## Lecture 2 reading edition

Open **lecture-2-book.html** for “Elimination with matrices”: ten sections, ten recreated board figures, ten original board reference frames, and the complete official transcript (775 cues). The standalone HTML includes all images and mathematics for offline reading. Lecture 1 links directly to it, and both books are linked from their lectures in the main reader.

Rebuild with `python3 scripts/draw_lecture2_figures.py` followed by `python3 scripts/build_lecture2_book.py`. Verify source preservation and numerical examples with `python3 scripts/verify_lecture2_book.py`.

## Lecture 3 reading edition

Open **lecture-3-book.html** for “Multiplication and inverse matrices”: twelve study sections, twelve recreated figures, twelve embedded board references, and the complete official transcript (743 cues). It covers the five multiplication views, singularity, inverse columns, and the complete Gauss–Jordan calculation. All content works offline. Links are available from Lecture 2’s book and Lecture 3 in the main reader.

Rebuild with `python3 scripts/draw_lecture3_figures.py` and `python3 scripts/build_lecture3_book.py`; verify with `python3 scripts/verify_lecture3_book.py`.

## Lecture 11 reading edition

Open **lecture-11-book.html** for “Matrix spaces; rank 1; small world graphs”: sixteen study sections, sixteen vector figures, sixteen original board references, and all 687 official caption cues. It includes matrix-space bases, intersections and sums, function spaces, rank-one outer products, rank counterexamples, the zero-sum subspace of R⁴, and illustrative graph distances. All text and images are embedded for offline reading. Lecture 10 and the main reader link directly to it.

Rebuild with `python3 scripts/draw_lecture11_figures.py` and `python3 scripts/build_lecture11_book.py`; verify with `python3 scripts/verify_lecture11_book.py`. The editable template is `web/lecture-11-book.html`; source provenance and figure files are retained in `book/lecture-11/`. Added proofs, completed bases, counterexamples, and illustrative curves and networks are marked as editorial.

## Lecture 12 reading edition

Open **lecture-12-book.html** for “Graphs, networks, incidence matrices”: sixteen study sections, sixteen vector figures, sixteen original board references, and all 763 official caption cues. The edition follows one numbered network through its incidence matrix, potential differences, four subspaces, loop currents, spanning tree, Euler count, and sourced equilibrium equation. It includes an explicit Laplacian and a checked grounded example, with editorial additions identified. The standalone page works offline and is linked from Lecture 11 and the main reader.

Rebuild with `python3 scripts/draw_lecture12_figures.py` and `python3 scripts/build_lecture12_book.py`; verify with `python3 scripts/verify_lecture12_book.py`. The template is `web/lecture-12-book.html`, with provenance and figures in `book/lecture-12/`. Connectivity assumptions, independent-cycle counts, electrical signs, and displaced original caption lines are explained in the edition.

## Lecture 13 reading edition

Open **lecture-13-book.html** for “Quiz 1 review”: eighteen study sections, eighteen vector figures, eighteen original lecture frames, and all 761 official caption cues. The worked review covers span dimensions, block elimination, the four subspaces, reconstructing a matrix from a complete solution, factored systems, particular-plus-nullspace solutions, counterexamples, row exchanges, and the closing orthogonality argument. All images and text are embedded for offline reading; Lecture 12 and the main reader link directly to it.

Rebuild with `python3 scripts/draw_lecture13_figures.py` and `python3 scripts/build_lecture13_book.py`; verify with `python3 scripts/verify_lecture13_book.py`. The template is `web/lecture-13-book.html`, with provenance and figures in `book/lecture-13/`. Added examples, proofs, block-reduction details, and qualifications are identified in the study text; interleaved original captions remain unchanged.

## Lecture 14 reading edition

Open **lecture-14-book.html** for “Orthogonal vectors and subspaces”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 767 official caption cues. The edition covers dot products, Pythagoras, orthogonal subspaces and complements, the normal line and null plane, and the introduction to least squares and AᵀA. Added proofs and bases are marked as editorial, and the spoken length/squared-length slip is clarified while preserving the transcript. The standalone page works offline and is linked from Lecture 13 and the main reader.

Rebuild with `python3 scripts/draw_lecture14_figures.py` and `python3 scripts/build_lecture14_book.py`; verify with `python3 scripts/verify_lecture14_book.py`. The template is `web/lecture-14-book.html`, with provenance and figures in `book/lecture-14/`.

## Lecture 15 reading edition

Open **lecture-15-book.html** for “Projections onto subspaces”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 731 official caption cues. It derives projection onto a line and a column space, distinguishes coefficients from projected vectors and matrices, checks symmetry and repeated projection, and sets up the three-point line fit. Its completed numerical fit is explicitly marked as an editorial preview of Lecture 16. All images and text are embedded for offline reading; Lecture 14 and the main reader link directly to it.

Rebuild with `python3 scripts/draw_lecture15_figures.py` and `python3 scripts/build_lecture15_book.py`; verify with `python3 scripts/verify_lecture15_book.py`. The template is `web/lecture-15-book.html`, with provenance and figures in `book/lecture-15/`. Coordinate illustrations, expanded proofs, basis invariance, and the numerical preview are identified as editorial additions.

## Lecture 16 reading edition

Open **lecture-16-book.html** for “Projection matrices and least squares”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 749 official caption cues. It completes the three-point line fit, derives the normal equations from calculus, checks the fitted vector and corrected residual, proves Gram-matrix invertibility, and introduces orthonormal columns. Explicit projector matrices and a numerical outlier comparison are identified as editorial additions. The standalone page works offline and is linked from Lecture 15 and the main reader.

Rebuild with `python3 scripts/draw_lecture16_figures.py` in a Python environment with Matplotlib, followed by `python3 scripts/build_lecture16_book.py`. Verify with `python3 scripts/verify_lecture16_book.py`. Only the drawing step needs Matplotlib for the two data charts; the build and verification use the standard library. The template is `web/lecture-16-book.html`, with provenance and figures in `book/lecture-16/`.


## Lecture 17 reading edition

Open **lecture-17-book.html** for “Orthogonal matrices and Gram–Schmidt”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 780 official caption cues. It distinguishes square orthogonal matrices from rectangular orthonormal bases, simplifies projections, works through Gram–Schmidt, and records the result as A = QR. Explicit projectors and the completed numerical R factor are identified as editorial additions. The standalone page works offline and is linked from Lecture 16 and the main reader.

Rebuild with `python3 scripts/draw_lecture17_figures.py` and `python3 scripts/build_lecture17_book.py`. Verify with `python3 scripts/verify_lecture17_book.py`. These steps use the Python standard library. The template is `web/lecture-17-book.html`, with provenance and figures in `book/lecture-17/`.


## Lecture 18 reading edition

Open **lecture-18-book.html** for “Properties of determinants”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 733 official caption cues. It builds the determinant from three defining properties, explains elimination and row-exchange signs, derives the two-by-two formula, and covers products, inverses, scaling, transpose, and permutation parity. Numerical illustrations and proof completions are marked as editorial additions. The standalone page works offline and is linked from Lecture 17 and the main reader.

Rebuild with `python3 scripts/draw_lecture18_figures.py` and `python3 scripts/build_lecture18_book.py`. Verify with `python3 scripts/verify_lecture18_book.py`. These steps use the Python standard library. The template is `web/lecture-18-book.html`, with provenance and figures in `book/lecture-18/`.


## Lecture 19 reading edition

Open **lecture-19-book.html** for “Determinant formulas and cofactors”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 949 official caption cues. It derives the permutation formula, checks a sparse four-by-four determinant, explains signed cofactors and expansion, and develops the tridiagonal recurrence with period six. Completed nullspace checks, sign explanations, and the periodicity proof are labeled as editorial additions. The standalone page works offline and is linked from Lecture 18 and the main reader.

Rebuild with `python3 scripts/draw_lecture19_figures.py` and `python3 scripts/build_lecture19_book.py`. Verify with `python3 scripts/verify_lecture19_book.py`. These steps use the Python standard library. The template is `web/lecture-19-book.html`, with provenance and figures in `book/lecture-19/`.


## Lecture 20 reading edition

Open **lecture-20-book.html** for “Cramer’s rule, inverse matrix, and volume”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 837 official caption cues. It derives the adjugate inverse formula, explains Cramer’s column replacement, and connects determinants with orientation, box volume, and triangle area. Added numerical examples and indexed proof details are labeled, and signed linearity is distinguished from ordinary area and volume. The standalone page works offline and is linked from Lecture 19 and the main reader.

Rebuild with `python3 scripts/draw_lecture20_figures.py` and `python3 scripts/build_lecture20_book.py`. Verify with `python3 scripts/verify_lecture20_book.py`. These steps use the Python standard library. The template is `web/lecture-20-book.html`, with provenance and figures in `book/lecture-20/`.


## Lecture 21 reading edition

Open **lecture-21-book.html** for “Eigenvalues and eigenvectors”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 826 official caption cues. It develops the eigenvector equation and characteristic polynomial through projections, a swap matrix, a symmetric example, a quarter-turn, and a repeated-root matrix with too few independent eigenvectors. Added counterexamples, complex eigenvectors, and qualifications about symmetry and multiplicity are labeled. The standalone page works offline and is linked from Lecture 20 and the main reader.

Rebuild with `python3 scripts/draw_lecture21_figures.py` and `python3 scripts/build_lecture21_book.py`. Verify with `python3 scripts/verify_lecture21_book.py`. These steps use the Python standard library. The template is `web/lecture-21-book.html`, with provenance and figures in `book/lecture-21/`.


## Lecture 22 reading edition

Open **lecture-22-book.html** for “Diagonalization and powers of A”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 851 official caption cues. It derives AS = SΛ, diagonalization and powers, explains when an eigenvector basis exists, and applies the method to difference equations and Fibonacci numbers. The added numerical example, proof qualifications, and exact completion of the Fibonacci coefficients and F₁₀₀ are labeled. The standalone page works offline and is linked from Lecture 21 and the main reader.

Rebuild with `python3 scripts/draw_lecture22_figures.py` and `python3 scripts/build_lecture22_book.py`. Verify with `python3 scripts/verify_lecture22_book.py`. These steps use the Python standard library. The template is `web/lecture-22-book.html`, with provenance and figures in `book/lecture-22/`.


## Lecture 23 reading edition

Open **lecture-23-book.html** for “Differential equations and exp(At)”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 838 official caption cues. It solves the two-component flow, distinguishes steady states from decay, derives the matrix exponential by its series and diagonalization, compares stability regions, and converts a second-order equation to a first-order system. The added component chart, explicit exponential, convergence details, and zero-root qualification are labeled. The standalone page works offline and is linked from Lecture 22 and the main reader.

Rebuild with `python3 scripts/draw_lecture23_figures.py` in a Python environment with Matplotlib, followed by `python3 scripts/build_lecture23_book.py`. Verify with `python3 scripts/verify_lecture23_book.py`. Only drawing the component chart needs Matplotlib; build and verification use the standard library. The template is `web/lecture-23-book.html`, with provenance and figures in `book/lecture-23/`.

## Lecture 24 reading edition

Open **lecture-24-book.html** for “Markov matrices and Fourier series”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 872 official caption cues. It explains column-stochastic matrices, stationary vectors and convergence conditions, solves the California–Massachusetts migration model, and connects orthonormal coordinates to Fourier coefficients. The stationary normalization, explicit power matrix, discrete migration chart, numerical projection example, and completed Fourier coefficient family are identified as additions. The raw Fourier functions’ norms and the distinction between L² convergence and pointwise equality are clarified. The standalone page works offline and is linked from Lecture 23 and the main reader.

Rebuild with `python3 scripts/draw_lecture24_figures.py` and `python3 scripts/build_lecture24_book.py`. The drawing step requires Matplotlib for the discrete component chart; in the current workspace, `/Users/chenguagnghui/miniconda3/bin/python scripts/draw_lecture24_figures.py` provides that dependency. Verify with `python3 scripts/verify_lecture24_book.py` (standard library). The template is `web/lecture-24-book.html`, with provenance and editable SVG figures in `book/lecture-24/`.

## Lecture 25 reading edition

Open **lecture-25-book.html** for “Symmetric matrices and positive definiteness”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 711 official caption cues. It covers orthogonal diagonalization, the complex-conjugate proof of real eigenvalues, Hermitian matrices, eigenprojectors, inertia, shifted sign counts, and positive-definiteness tests. Added numerical examples, proof steps, quadratic-form equivalence, LDLᵀ factors, and square completion are identified. The edition clarifies repeated eigenspaces, zero-weight spectral terms, symmetric-elimination assumptions, leading principal minors, and the sign needed for decay in differential equations. All text and images are embedded for offline reading; Lecture 24 and the main reader link directly to it.

Rebuild with `python3 scripts/draw_lecture25_figures.py` and `python3 scripts/build_lecture25_book.py`. Verify with `python3 scripts/verify_lecture25_book.py`. These steps use the Python standard library; verification also uses Node.js to check the reader controls. The template is `web/lecture-25-book.html`, with provenance and editable SVG figures in `book/lecture-25/`.

## Lecture 26 reading edition

Open **lecture-26-book.html** for “Complex matrices and the fast Fourier transform”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 745 official caption cues. It covers conjugate inner products, Hermitian and unitary matrices, roots of unity, Fourier orthogonality and inverses, even/odd factorization, twiddle factors, recursion, and operation counts. Added proof steps, Hermitian eigenvalues, a complete four-point FFT calculation, and the bit-reversal explanation are identified. The lecture’s positive-exponent convention is retained, with raw and unitary normalization kept explicit. Multiplication counts are distinguished from total arithmetic and elapsed time. All text and images are embedded for offline reading; Lecture 25 and the main reader link directly to it.

Rebuild with `python3 scripts/draw_lecture26_figures.py` and `python3 scripts/build_lecture26_book.py`. Verify with `python3 scripts/verify_lecture26_book.py`. These use the Python standard library; verification also uses Node.js for reader-control checks. The template is `web/lecture-26-book.html`, with provenance and editable SVG figures in `book/lecture-26/`. The original board frames and their timestamps are retained in `sources/lecture-26-frames/`.

## Lecture 27 reading edition

Open **lecture-27-book.html** for “Positive definite matrices and minima”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 766 official caption cues. It follows the matrix [2 6;6 c] through indefinite, semidefinite, and positive definite cases, then connects quadratic forms to square completion, elimination, Hessians, and principal-axis geometry. The three-by-three tridiagonal example includes exact eigenpairs, completed LDLᵀ factors, and a plotted ellipsoid. Added proofs and calculations are labeled. The edition clarifies the sufficient Hessian test, the factor 2 in the Hessian of vᵀAv, and reciprocal-square-root semiaxis lengths. All content is embedded for offline reading; Lecture 26 and the main reader link directly to it.

Rebuild with `python3 scripts/draw_lecture27_figures.py` in a Python environment with Matplotlib, followed by `python3 scripts/build_lecture27_book.py`. In this workspace, `/Users/chenguagnghui/miniconda3/bin/python scripts/draw_lecture27_figures.py` provides the plotting dependency. Verify with `python3 scripts/verify_lecture27_book.py` (Python standard library plus Node.js for reader controls). The template is `web/lecture-27-book.html`, with provenance and editable SVG figures in `book/lecture-27/`. Original frames and timestamps are retained in `sources/lecture-27-frames/`.

## Lecture 28 reading edition

Open **lecture-28-book.html** for “Similar matrices and Jordan form”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 720 official caption cues. It completes the positive-definiteness recap and Gram-matrix argument, follows the worked shear transformation and eigenvector coordinates, and explains repeated roots through Jordan chains and the four-by-four block examples. Added basis transformations and proofs using powers distinguish blocks of sizes 3+1 from 2+2. The field needed for Jordan form, the meaning of an independent eigenvector, and the numerical limitations of positive definiteness and Jordan classification are clarified. All content is embedded for offline reading; Lecture 27 and the main reader link directly to it.

Rebuild with `python3 scripts/draw_lecture28_figures.py` and `python3 scripts/build_lecture28_book.py`. Verify with `python3 scripts/verify_lecture28_book.py` (Python standard library plus Node.js for reader controls). The template is `web/lecture-28-book.html`, with provenance and editable SVG figures in `book/lecture-28/`. Original frames and timestamps are retained in `sources/lecture-28-frames/`.

## Lecture 29 reading edition

Open **lecture-29-book.html** for “Singular value decomposition”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 615 official caption cues. It develops the paired orthonormal bases and Gram-matrix construction, works both the full-rank and rank-one examples, and identifies bases for all four fundamental subspaces. The first example’s unresolved sign mismatch is corrected explicitly while preserving the original discussion. Added existence proof details, computed circle-to-ellipse geometry, projector identities, and stretch bounds are labeled. Full and reduced factor dimensions, rectangular zero multiplicities, and consistent singular-vector pairing are clarified. All content is embedded for offline reading; Lecture 28 and the main reader link directly to it.

Rebuild with `python3 scripts/draw_lecture29_figures.py` and `python3 scripts/build_lecture29_book.py`. Verify with `python3 scripts/verify_lecture29_book.py` (Python standard library plus Node.js for reader controls). The template is `web/lecture-29-book.html`, with provenance and editable SVG figures in `book/lecture-29/`. Original frames and timestamps are retained in `sources/lecture-29-frames/`.

## Lecture 30 reading edition

Open **lecture-30-book.html** for “Linear transformations and their matrices”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 729 official caption cues. It follows projections, linearity tests, rotation and reflection, basis coordinates, matrix columns, and differentiation of quadratic polynomials. Computed house geometry, numerical changes of basis, proof completions, and a second-derivative product are identified as additions. The edition distinguishes a map from its coordinate matrix, requires output coordinates in the column rule, and qualifies the inverse discussion for bijective maps. All content is embedded for offline reading; Lecture 29 and the main reader link directly to it.

Rebuild with `python3 scripts/draw_lecture30_figures.py` and `python3 scripts/build_lecture30_book.py`. Verify with `python3 scripts/verify_lecture30_book.py` (Python standard library plus Node.js for reader controls). The template is `web/lecture-30-book.html`, with provenance and editable SVG figures in `book/lecture-30/`. Original frames and timestamps are retained in `sources/lecture-30-frames/`.

## Lecture 31 reading edition

Open **lecture-31-book.html** for “Change of basis; image compression”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 755 official caption cues. It develops image vectors, reversible transforms, lossy coefficient approximation, the eight-vector Haar basis, and similarity of coordinate matrices. The completed Haar matrix, exact inverse and normalization identities, a measured compression example, and a two-pixel averaging calculation are identified as additions. Primary references clarify baseline JPEG’s DCT and distinguish the historical codec discussion from current operational claims. Coefficient counts are distinguished from encoded file sizes, adaptive thresholding from fixed linear filtering, and diagonalization from universally optimal signal compression. All content is embedded for offline reading; Lecture 30 and the main reader link directly to it.

Rebuild with `python3 scripts/draw_lecture31_figures.py` and `python3 scripts/build_lecture31_book.py`. Verify with `python3 scripts/verify_lecture31_book.py` (Python standard library plus Node.js for reader controls). The template is `web/lecture-31-book.html`, with provenance and editable SVG figures in `book/lecture-31/`. Original frames and timestamps are retained in `sources/lecture-31-frames/`.

## Lecture 32 reading edition

Open **lecture-32-book.html** for “Quiz 3 review”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 794 official caption cues. It solves the skew-symmetric differential system, completes the parameterized eigenbasis question, revisits SVD sign pairing and rank, and derives projections from symmetric orthogonal matrices. Added exact eigenvectors, a real periodic solution, a polynomial matrix exponential, explicit parameter matrices, and concrete SVD checks are labeled. Complex orthogonality and normality, real versus Hermitian symmetry, unit-circle Markov eigenvalues, and orthogonal-projection conditions are clarified. All content is embedded for offline reading; Lecture 31 and the main reader link directly to it.

Rebuild with `python3 scripts/draw_lecture32_figures.py` and `python3 scripts/build_lecture32_book.py`. Verify with `python3 scripts/verify_lecture32_book.py` (Python standard library plus Node.js for reader controls). The template is `web/lecture-32-book.html`, with provenance and editable SVG figures in `book/lecture-32/`. Original frames and timestamps are retained in `sources/lecture-32-frames/`.

## Lecture 33 reading edition

Open **lecture-33-book.html** for “Left and right inverses; pseudoinverse”: seventeen study sections, seventeen vector figures, seventeen original lecture references, and all 654 official caption cues. It connects rank conditions and one-sided inverses to the four-subspace bijection, then constructs the Moore–Penrose pseudoinverse through the SVD. Added tall, wide, and rank-deficient examples verify the canonical inverse formulas, orthogonal projectors, and a minimum-norm least-squares solution. Arbitrary one-sided inverses and oblique projections, square-case exceptions, singular Gram matrices, and the dimensions of rectangular pseudoinverse products are clarified. All content is embedded for offline reading; Lecture 32 and the main reader link directly to it.

Rebuild with `python3 scripts/draw_lecture33_figures.py` and `python3 scripts/build_lecture33_book.py`. Verify with `python3 scripts/verify_lecture33_book.py` (Python standard library plus Node.js for reader controls). The template is `web/lecture-33-book.html`, with provenance and editable SVG figures in `book/lecture-33/`. Original frames and timestamps are retained in `sources/lecture-33-frames/`.


## Lecture 34 reading edition

Open **lecture-34-book.html** for “Final course review”: nineteen study sections, nineteen vector figures, nineteen original lecture references, and all 667 official caption cues. It works through solvability and rank, rectangular Gram matrices, column relations, orthogonal projection, Markov eigenvalues and steady states, matrix reconstruction, complex orthogonality, and the final least-squares line fit. Completed calculations include the full Markov evolution, the numerical line projector, the reconstructed matrix, and the fitted heights and residual. Consistency assumptions, independent exam parts, stochastic conventions, and conjugate-transpose orthogonality are clarified. All content is embedded for offline reading; Lecture 33 and the main reader link directly to it.

Rebuild with `python3 scripts/draw_lecture34_figures.py` and `python3 scripts/build_lecture34_book.py`. Verify with `python3 scripts/verify_lecture34_book.py` (Python standard library plus Node.js for reader controls). The template is `web/lecture-34-book.html`, with provenance and editable SVG figures in `book/lecture-34/`. Original frames and timestamps are retained in `sources/lecture-34-frames/`.
