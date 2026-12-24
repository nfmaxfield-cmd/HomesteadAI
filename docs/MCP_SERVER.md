# homestead-tools: the dose calculator and card search inside LM Studio

## What it is
A small program that LM Studio starts in the background. It gives the AI four tools:

| Tool | What the AI uses it for |
|---|---|
| `drug_dose` | A medicine dose for one person's age and weight (the number as weighed plus its unit: `weight_unit` kg, lb or g, required), from the vetted dose table only, with warnings, sources and the entry's status |
| `list_medicines` | Which medicines and uses are in the dose table |
| `search_cards` | Keyword search of the homestead cards (first aid, water, food, farming, repairs ...) |
| `get_card` | The whole text of one card, by its id (e.g. H001) |

Every answer carries the **status** (Verified, Provisional or Unverified) and what that status means, so the AI can tell you how far to trust it.

- It needs **only Python**. Nothing else has to be installed (it has its own built-in MCP code).
- It works with **no internet**.
- Files: `tools/homestead_tools/server.py` (the server), `cards.py` (card reading and search), `build_index.py` (makes searching faster), `calc_safety.py` (the dose calculator, unchanged).

---

## Part A — Do these while the internet still works (15 minutes)

### Step A1 — Install Python (5 minutes)
1. Open **Microsoft Edge**. In the address bar type `python.org/downloads` and press **Enter**.
2. Click the big yellow **Download Python 3.1x.x** button (any version 3.11 or newer is fine).
3. When the download finishes, click the downloaded file (bottom or top-right of Edge) to run it.
4. In the first installer window, **tick the box "Add python.exe to PATH"** at the bottom. Then click **Install Now**.
5. Wait for **Setup was successful**, then click **Close**.

**You should see:** "Setup was successful".

### Step A2 — Keep a copy of the Python installer for later (1 minute)
1. Press **Windows key + E** to open File Explorer, click **Downloads**.
2. Right-click the file that starts with `python-3` and ends in `.exe` → **Copy**.
3. Open your backup SSD's **OfflineAI-Backup** folder → right-click an empty spot → **Paste**.

**You should see:** the `python-3....exe` file on the SSD. With it you can reinstall Python with no internet.

### Step A3 — Put the HomesteadAI folder on the laptop (5 minutes)
1. In Edge, go to the HomesteadAI page on GitHub and sign in if asked.
2. Click the green **Code** button → **Download ZIP**.
3. In File Explorer → **Downloads**, right-click **HomesteadAI-main.zip** → **Extract All...** → **Extract**.
4. A folder **HomesteadAI-main** opens. Go up one level so you see that folder. Right-click it → **Rename** → type `HomesteadAI` → **Enter**.
5. Right-click **HomesteadAI** → **Cut**. In the left bar click **This PC** → **Local Disk (C:)** → **Users** → your user name folder. Right-click an empty spot → **Paste**.

**You should see:** the folder `C:\Users\YOURNAME\HomesteadAI`, with `cards`, `docs` and `tools` inside it.

### Step A4 — Optional: the official MCP package, saved for offline use (3 minutes)
Not needed. Only do this if a later LM Studio update stops working with the built-in server (then you start the server with `--sdk`, see "If something goes wrong").
1. Press the **Windows key**, type `PowerShell`, click **Windows PowerShell**.
2. Type this and press **Enter** (it saves the package files into a `wheels` folder):

   ```
   py -m pip download mcp -d C:\Users\YOURNAME\HomesteadAI\wheels
   ```

3. Then type this and press **Enter** (it installs from that folder, no internet used):

   ```
   py -m pip install --no-index --find-links C:\Users\YOURNAME\HomesteadAI\wheels mcp
   ```

**You should see:** `Successfully installed ... mcp-...`. The `wheels` folder can later reinstall it with the second command, with no internet.

---

## Part B — Set it up (10 minutes, no internet needed)

### Step B1 — Find your Python path (1 minute)
1. Press the **Windows key**, type `PowerShell`, click **Windows PowerShell**.
2. Type this and press **Enter**:

   ```
   py -0p
   ```

**You should see:** a line like `-V:3.13 *  C:\Users\YOURNAME\AppData\Local\Programs\Python\Python313\python.exe`. Write down the part from `C:\` to `python.exe`. That is your **Python path**.

### Step B2 — Build the card index (1 minute)
In the same PowerShell window, type this and press **Enter**:

```
py C:\Users\YOURNAME\HomesteadAI\tools\homestead_tools\build_index.py
```

**You should see:** `Indexed 324 cards ...` (the number grows as cards are added), a `Status:` line, and `Wrote ...cards_index.json`.
Run this again whenever you copy in new cards. If you forget, nothing breaks; searching is just slower.

### Step B3 — The one-line test (1 minute)
In the same PowerShell window, type this and press **Enter**:

```
py C:\Users\YOURNAME\HomesteadAI\tools\homestead_tools\server.py --selftest
```

**You should see** six lines, ending with `SELFTEST DONE`. `Cards loaded` and `Medicines in dose table` must be more than 0, and the dose line must say `answered`. That line ends `| status: None`: this is normal (paracetamol has several uses, so the check gets a "choose" list, which has no single status; it was the same before round 19).

### Step B4 — Add it to LM Studio (5 minutes)
1. Open **LM Studio**, click the **speech-bubble (Chat)** icon in the left bar, and load **qwen3.5-9b** (top bar **Select a model to load** → **qwen3.5-9b**).
2. In the right-hand panel click the **Program** tab (if there is no panel, click the small **sidebar icon** in the top-right corner).
3. Click **Install** → **Edit mcp.json**. A text editor opens inside LM Studio.
4. Press **Ctrl + A**, then **Delete**. Paste the text below. Then:
   - replace **every** `YOURNAME` with your Windows user name;
   - replace the whole `"command"` line of **homestead-tools** with your **Python path** from Step B1, written with **double backslashes `\\`**.

   If you did the Kiwix add-on (Part 4 of the build instructions), use this (both tools):

   ```
   {
     "mcpServers": {
       "kiwix-library": {
         "command": "C:\\Users\\YOURNAME\\.local\\bin\\openzim-mcp.exe",
         "args": ["C:\\OfflineAI\\Library"]
       },
       "homestead-tools": {
         "command": "C:\\Users\\YOURNAME\\AppData\\Local\\Programs\\Python\\Python313\\python.exe",
         "args": ["C:\\Users\\YOURNAME\\HomesteadAI\\tools\\homestead_tools\\server.py"],
         "env": {
           "HOMESTEAD_TOOLDATA": "C:\\Users\\YOURNAME\\HomesteadAI\\tools\\data",
           "HOMESTEAD_CARDS": "C:\\Users\\YOURNAME\\HomesteadAI\\cards"
         }
       }
     }
   }
   ```

   If you skipped the Kiwix add-on, use this:

   ```
   {
     "mcpServers": {
       "homestead-tools": {
         "command": "C:\\Users\\YOURNAME\\AppData\\Local\\Programs\\Python\\Python313\\python.exe",
         "args": ["C:\\Users\\YOURNAME\\HomesteadAI\\tools\\homestead_tools\\server.py"],
         "env": {
           "HOMESTEAD_TOOLDATA": "C:\\Users\\YOURNAME\\HomesteadAI\\tools\\data",
           "HOMESTEAD_CARDS": "C:\\Users\\YOURNAME\\HomesteadAI\\cards"
         }
       }
     }
   }
   ```

5. Press **Ctrl + S** to save.
6. In the **Program** tab, make sure **homestead-tools** is listed and its switch is **on**.

**You should see:** **homestead-tools** in a green or "on" state, with four tools under it: `drug_dose`, `list_medicines`, `search_cards`, `get_card`.

### Step B5 — Test it in the chat (2 minutes)
1. In the LM Studio chat box type: `Use search_cards to find what the library says about trench foot, then tell me the card id and its status.` Press **Enter**.
2. When LM Studio asks to allow the tool call, click **Allow** (tick "always allow" for this tool if offered).
3. Then type: `Use drug_dose: paracetamol for a 6 year old who weighs 20 kg, for fever.` Press **Enter** and allow the tool call.

**You should see:** a grey "tool call" box each time. The first answer names card **H001** and says **Provisional**. The second gives a dose with its warnings and says its status.

### Step B6 — Optional: tell the model to always use the tools (2 minutes)
In the chat's right-hand panel, find **System Prompt** and paste:

```
For any medicine dose, call drug_dose and give only what it returns; never dose from memory. Ask how the person was weighed (kilograms, pounds or grams); pass the number exactly as weighed with weight_unit kg, lb or g; never convert it yourself. If it returns WEIGHT UNIT MISSING or CHECK THE WEIGHT, ask again and re-check the number and its unit. If drug_dose returns `choose`, ask which use and call again with that id. If it returns `confirm`, ask the person its question; call again with the entry id only if the answer is yes. If it returns `error`, give no dose and follow its seek_help. If it returns pregnancy_warning, say it first. For practical questions, call search_cards, then get_card. Always say the status (Verified, Provisional or Unverified) of the card or dose you used.
```

---

## If something goes wrong
- **Red error next to homestead-tools in LM Studio:** the Python path or the server path is wrong. Run Step B1 again and compare letter by letter. Every `\` must be written `\\`.
- **Still red after checking the paths:** delete the four `"env"` lines (from `"env": {` to its closing `}` and the comma before it). The server finds the data by itself when the HomesteadAI folder is kept as it is.
- **Still red:** change the args line to
  `"args": ["C:\\Users\\YOURNAME\\HomesteadAI\\tools\\homestead_tools\\server.py", "--sdk"]`
  (only works if you did Step A4).
- **The selftest says ERROR or 0 cards:** the HomesteadAI folder is not where the command says. Check Step A3.

## Notes for maintainers
- Built-in server: newline-delimited JSON-RPC 2.0 on stdin/stdout, methods `initialize`, `ping`, `tools/list`, `tools/call` (plus empty `resources/list`, `prompts/list`). Tested with the official `mcp` 2.3.0 Python client.
- `--sdk` runs the same tools through `mcp` 2.x (`MCPServer`). The SDK renamed FastMCP to MCPServer in 2.0, which is why the built-in server is the default: no package version can break it.
- Weight unit (round 19): `drug_dose` needs `weight` (the number exactly as weighed) and `weight_unit` (`kg`, `lb` or `g`; both are `required` in the schema, with the unit enum, on the built-in and the `--sdk` path). The tool converts (1 lb = 0.45359237 kg, NIST, from `growth_limits.json`; g / 1000) before every check. No unit = `WEIGHT UNIT MISSING - NO DOSE GIVEN` (kg is never assumed); ounces, stone and mg are refused. `weight_kg` is an old name, no longer offered to the model, accepted only with `weight_unit` `kg`. Toggles in `calc_safety.py`: `ASSUME_KG_WHEN_UNIT_MISSING` (default off), `UNDER5_FLOOR` (under-5 decimal-slip floor, default on), `LB_KG_READING_GATE` (an lb number that reads as a normal kg weight needs `weight confirmed`, default on). Command line: `calc_safety.py MEDICINE AGE WEIGHT --unit kg|lb|g [INDICATION] [ROUTE] [--pregnant]`.
- Weight check (round 18): `drug_dose` refuses a weight that is not plausible for the age (grams, pounds, slipped decimal) and asks to re-check; limits are in `tools/data/growth_limits.json` (same folder as the dose table; `HOMESTEAD_GROWTH` overrides). A real but unusual weight is confirmed with `weight_confirmed: true` or a separate `, weight confirmed` clause in the indication.
- Env: `HOMESTEAD_TOOLDATA` (dose table and index folder), `HOMESTEAD_CARDS` (cards folder), `HOMESTEAD_CARDS_INDEX` (index file).
- `cards_index.json` is not committed (it is rebuilt from the cards); a card whose file size or modified time differs from the index is re-read from its file.
- Tests: `cd tools && python3 -m pytest -q homestead_tools`.

## Not confirmed (no web check was allowed for this build)
- That LM Studio's `mcp.json` accepts the `"env"` block (it follows the common `mcpServers` format, which has `env`). The "If something goes wrong" steps cover it.
- The Python install folder name (`Python313` here) depends on the version you install; Step B1 shows the real one.
- Button and tab names in LM Studio, as in the build instructions, may differ slightly by version.
