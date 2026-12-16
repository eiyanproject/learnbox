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
