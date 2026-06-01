# Magnet AI Detector

This program requires Python 3.x to run as well as Windows 10/11 with Powershell. All other requirements will be setup automatically.

To run the program, simply run `./run.ps1` on Powershell.

If you get an error about RAM, go to line 96 on `main.py` and reduce the `num_ctx` variable.

The program will return a score between 1 to 5 if it succeeds. The scores are as such:

- 1 (Perfect): No damage.

- 2 (Minor): Very slight scratches, maybe a tiny spot of rust. Functional.

- 3 (Moderate): Visible rust, some plating loss, but still holds together and functions reasonably well.

- 4 (Significant): Heavy rust, large chunks of plating gone, structural integrity might be compromised (crumbling), significantly reduced magnetic strength (potentially).

- 5 (Severe): Crumbling, falling apart, completely rusted through.
