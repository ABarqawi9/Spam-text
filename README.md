# Message Automation Script

A short Python script that automates typing. It reads messages from a text file, types each line into whichever window is active, and presses Enter after each one.

I built it to explore keyboard automation with PyAutoGUI. The same approach can be used to fill in repetitive text or test input fields.

## How it works

1. The script waits 4 seconds so you can switch to the target window.
2. It reads the message file one line at a time.
3. It types each line and presses Enter.

## Built with

Python and [PyAutoGUI](https://pyautogui.readthedocs.io/)

## Run it locally

```bash
git clone https://github.com/ABarqawi9/Spam-text.git
cd Spam-text
python3 -m venv .venv
source .venv/bin/activate
pip install pyautogui
```

On Windows, use `python` instead of `python3` and activate the environment with `.venv\Scripts\activate`. Then:

1. Add your text to `message.txt`, one message per line.
2. In `app.py`, change the file path from `ayh\message.txt` to `message.txt`.
3. Run `python app.py` and click into the target window within 4 seconds.

To stop the script early, move your mouse to a corner of the screen, which triggers PyAutoGUI's built-in fail-safe. On macOS, you'll need to allow your terminal under Accessibility settings.

## Responsible use

Please use this only in your own apps and test environments, or with people who have agreed to it. Sending unwanted bulk messages can break a platform's rules.

## Possible improvements

- Set the delay and file path from the command line
- Add a simple graphical interface
- Add a stop key

## Author

**Abdelrahman Barqawi** · [GitHub](https://github.com/ABarqawi9)
