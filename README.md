[English](README.md) | [日本語](README.jp.md)

# Extract line drawing

Captures the screen continuously in real time and extracts line drawings. The mouse cursor is displayed as a circle. Have fun changing the applied function (sobel_operator) and adjusting the parameters.

https://github.com/user-attachments/assets/eb600ec5-6da0-4971-b84a-9528549af17f

\* This was created to block out color and texture information and search for references for shapes.

## Windows execution example (for developers)

1. Follow [this link](https://learn.microsoft.com/en-us/windows/python/scripting) to install Python and Git.
2. Open Git Bash and run the following commands.

```bash
git clone https://github.com/nut753908/extract-line-drawing.git
cd extract-line-drawing

python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt

python sample.py # Press 'q' to stop.

deactivate
```
