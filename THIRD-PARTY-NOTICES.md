# Third-party notices

The AWS track includes practice questions from these openly licensed
question banks. Their authors publish them as original questions, not copied
from the certification exams. Wording is kept; answer options are reordered
and explanations reformatted to fit learnbox's question format.

| Bank | Author | Commit | Used in | Question ids |
|---|---|---|---|---|
| [aws-saa-tips](https://github.com/BerkayCakibey/aws-saa-tips) | Berkay Cakibey | 0c2d2e8 | `content/aws/saa/05-open-bank` (325) | `open-saa-q001`... |
| [aws-cloudops-engineer-associate](https://github.com/zghanw/aws-cloudops-engineer-associate) | zghanw | c2e7acc | `content/aws/soa/*` (325) | `zg-soa-...` |
| [aws-trainer](https://github.com/renehmj/aws-trainer) | Reneh Majnounian | 842dc87 | `content/aws/saa/01-04` (229), `dva/*` (8), `sap/*` (16), `dop/*` (17) | `rm-saa-...`, `rm-dva-...`, `rm-sap-...`, `rm-dop-...` |

All three are under the MIT licence, reproduced below with each copyright
line.

## MIT licence text

    Copyright (c) 2026 Berkay Cakibey
    Copyright (c) 2026 zghanw
    Copyright (c) 2026 Reneh Majnounian

    Permission is hereby granted, free of charge, to any person obtaining a copy
    of this software and associated documentation files (the "Software"), to deal
    in the Software without restriction, including without limitation the rights
    to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
    copies of the Software, and to permit persons to whom the Software is
    furnished to do so, subject to the following conditions:

    The above copyright notice and this permission notice shall be included in all
    copies or substantial portions of the Software.

    THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
    IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
    FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
    AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
    LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
    OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
    SOFTWARE.

## The official Python tutorial

`content/python/tutorial` is [The Python Tutorial](https://docs.python.org/3/tutorial/)
from the Python 3.15.3 documentation. Copyright © 2001 Python Software
Foundation; All Rights Reserved. It is under the PSF License Version 2; its
code examples are also under the Zero-Clause BSD licence. This project is not
affiliated with or endorsed by the Python Software Foundation.

Changes made: converted from reStructuredText to Markdown by
`scripts/import-python-tutorial.py`, with links pointing at docs.python.org or
at the other chapters here, and a title, summary and blank practice file
(`try.py`) added to each chapter. The wording is unchanged. The word list that
opens each chapter ("Chapter 0") is LearnBox's own and not from python.org.

### PSF License Version 2

    1. This LICENSE AGREEMENT is between the Python Software Foundation ("PSF"), and
       the Individual or Organization ("Licensee") accessing and otherwise using this
       software ("Python") in source or binary form and its associated documentation.

    2. Subject to the terms and conditions of this License Agreement, PSF hereby
       grants Licensee a nonexclusive, royalty-free, world-wide license to reproduce,
       analyze, test, perform and/or display publicly, prepare derivative works,
       distribute, and otherwise use Python alone or in any derivative
       version, provided, however, that PSF's License Agreement and PSF's notice of
       copyright, i.e., "Copyright © 2001 Python Software Foundation; All Rights
       Reserved" are retained in Python alone or in any derivative version
       prepared by Licensee.

    3. In the event Licensee prepares a derivative work that is based on or
       incorporates Python or any part thereof, and wants to make the
       derivative work available to others as provided herein, then Licensee hereby
       agrees to include in any such work a brief summary of the changes made to Python.

    4. PSF is making Python available to Licensee on an "AS IS" basis.
       PSF MAKES NO REPRESENTATIONS OR WARRANTIES, EXPRESS OR IMPLIED.  BY WAY OF
       EXAMPLE, BUT NOT LIMITATION, PSF MAKES NO AND DISCLAIMS ANY REPRESENTATION OR
       WARRANTY OF MERCHANTABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE OR THAT THE
       USE OF PYTHON WILL NOT INFRINGE ANY THIRD PARTY RIGHTS.

    5. PSF SHALL NOT BE LIABLE TO LICENSEE OR ANY OTHER USERS OF PYTHON
       FOR ANY INCIDENTAL, SPECIAL, OR CONSEQUENTIAL DAMAGES OR LOSS AS A RESULT OF
       MODIFYING, DISTRIBUTING, OR OTHERWISE USING PYTHON, OR ANY DERIVATIVE
       THEREOF, EVEN IF ADVISED OF THE POSSIBILITY THEREOF.

    6. This License Agreement will automatically terminate upon a material breach of
       its terms and conditions.

    7. Nothing in this License Agreement shall be deemed to create any relationship
       of agency, partnership, or joint venture between PSF and Licensee.  This License
       Agreement does not grant permission to use PSF trademarks or trade name in a
       trademark sense to endorse or promote products or services of Licensee, or any
       third party.

    8. By copying, installing or otherwise using Python, Licensee agrees
       to be bound by the terms and conditions of this License Agreement.

### Zero-Clause BSD licence, for the code examples

    Permission to use, copy, modify, and/or distribute this software for any
    purpose with or without fee is hereby granted.

    THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH
    REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY
    AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT,
    INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM
    LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR
    OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR
    PERFORMANCE OF THIS SOFTWARE.

## Listen: the learnbox-tts voice service

Lessons are read aloud by `tts/learnbox_tts.py`, a separate program that
learnbox talks to over a Unix socket and never links. Nothing below is in
this repository: `scripts/install.sh` downloads it on the container, the
newest version each time.

| Component | Licence | How it is used |
|---|---|---|
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) model weights (hexgrad), as ONNX files from the [kokoro-onnx releases](https://github.com/thewh1teagle/kokoro-onnx/releases) | Apache-2.0 | the voice; downloaded and checked against the release's SHA-256 digests |
| [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) | MIT | runs the model (Python package) |
| [ONNX Runtime](https://github.com/microsoft/onnxruntime) | MIT | inference (Python package) |
| [phonemizer](https://github.com/bootphon/phonemizer) | GPL-3.0 | text to phonemes, inside the voice service only (Python package) |
| [espeak-ng](https://github.com/espeak-ng/espeak-ng), through [espeakng-loader](https://github.com/thewh1teagle/espeakng-loader) | GPL-3.0-or-later | the phonemizer's backend, loaded by the voice service only |
| [FFmpeg](https://ffmpeg.org/) (Debian's package) | GPL-2.0-or-later / LGPL-2.1-or-later | filters and encodes each chunk; run as a separate program |
| NumPy, prometheus_client | BSD-3-Clause, Apache-2.0 | arrays; the service's metrics |

The GPL parts run only inside the voice service's own process (or, for
FFmpeg, as a program it starts). learnbox itself sends that service text over
a socket and gets audio back; none of them is compiled into or linked with
the learnbox binary or the web pages.

The background loop the player can play under the voice,
`web/public/listen/lofi-bed.opus`, is original to this project: every sound
is synthesised by `scripts/make-lofi-bed.py`, with no samples.

## Microblog

The project "Microblog" in `content/real-python/` follows the design of
[Microblog](https://github.com/miguelgrinberg/microblog) by Miguel Grinberg, and
parts of its code come from there. The lesson texts are written for learnbox. It
is under the MIT licence reproduced earlier in this file:

    Copyright (c) 2017 Miguel Grinberg

A copy of the licence is also in the project's own folder, so it stays with the
code a learner keeps.
