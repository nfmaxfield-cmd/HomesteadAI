# Offline AI + Offline Library — Setup Instructions

**Laptop:** Dell Inspiron 16 5630 · Core i7-1360P · 16 GB RAM (15.7 GB usable) · Intel Iris Xe graphics · Windows 11 Home 25H2 · about 680 GB free on C:
**Researched:** 28 October 2026
**Total time:** about 2 to 3 hours of hands-on work, plus overnight downloads (the big library files take most of the time).

---

## What you are building

| Piece | What it does | Where it lives |
|---|---|---|
| **LM Studio** 0.4.26 | Runs the AI models on the laptop, with no internet | App: installed normally. Models: `C:\Users\<your name>\.lmstudio\models` |
| **Kiwix Desktop** 2.5.1 | Reads offline copies of Wikipedia, medical wikis, repair guides and Q&A sites | `C:\OfflineAI\Kiwix` (app) and `C:\OfflineAI\Library` (the library files) |
| **AnythingLLM Desktop** 1.19.0 | Lets the AI answer questions from your own PDFs, using LM Studio as its "brain" | `C:\Users\<your name>\AppData\Roaming\anythingllm-desktop\storage` |
| **openzim-mcp** 3.4.0 (optional, Part 4) | Lets the AI in LM Studio search the Kiwix library itself | A small add-on, installed with three typed commands |

**How the AI and the library fit together:** The AI models (LM Studio) and the library (Kiwix) are separate programs. The library is the reliable, complete source. The AI is good at explaining, summarizing and reasoning, but it can be confidently wrong. On anything that matters (medical, electrical, structural), look the answer up in Kiwix. Part 4 lets the AI search Kiwix itself, but that link is the least reliable piece, so it is optional.

---

## Part 0 — Get the laptop ready (10 minutes, needs internet)

### Step 0.1 — Make the main folder

1. Open **File Explorer**. Click the yellow folder icon on the taskbar, or press **Windows key + E**.
2. In the left panel, click **This PC**, then double-click **Local Disk (C:)**.
3. Right-click an empty white area, then click **New** → **Folder**. Type `OfflineAI` and press **Enter**.
4. Double-click the new **OfflineAI** folder. Inside it, make four more folders the same way, named exactly:
   - `Kiwix`
   - `Library`
   - `Documents`
   - `Installers`

**You should see:** `C:\OfflineAI` containing four folders: Documents, Installers, Kiwix and Library.

*Why `Installers`: you will save a copy of every installer here. Then, if internet is ever gone, you can still install everything on another computer from the backup drive.*

### Step 0.2 — Stop the laptop from sleeping during overnight downloads

1. Press the **Windows key**, type `Power`, and click **Power, sleep and battery settings**.
2. Click **Screen, sleep, & hibernate timeouts** to open it.
3. Set **When plugged in, put my device to sleep after** to **Never**.
4. Leave the laptop **plugged in** for every long download.

**You should see:** "Never" next to the plugged-in sleep setting. (You can change it back once everything is set up.)

---

## Part 1 — LM Studio and the AI models

### Step 1.1 — Download and install LM Studio (5 minutes)

1. Open **Microsoft Edge** (or your usual browser). Click the address bar at the top, type `lmstudio.ai/download` and press **Enter**.
2. Click the button **Download LM Studio for Windows 0.4.26**. The number may be higher by the time you do this, which is fine. **Do not** click "Download Bionic". That is a different app.
3. When the download finishes, open **File Explorer**, click **Downloads** in the left panel, and find the file starting with `LM-Studio`. Right-click it → **Copy**. Go to `C:\OfflineAI\Installers`, right-click an empty area → **Paste**. (This is your offline spare copy.)
4. Go back to **Downloads** and double-click the LM Studio file to install it. If Windows asks "Do you want to allow this app to make changes?", click **Yes**. If it asks who to install for, choose **Only for me**.
5. When it finishes, LM Studio opens by itself.

**You should see:** an LM Studio welcome screen. If it offers to download a first model, click **Skip** (wording may be "Skip onboarding" or similar). You will pick models yourself in Step 1.2.

*On first launch LM Studio may download its "runtime" (the engine that runs models) on its own. Let it finish while you are online.*

### Step 1.2 — Download the AI models (about 20 GB in total; 30 minutes to 2 hours depending on internet)

You will download **three** models plus **one** small backup model. You only ever **use one at a time**. Each one fits in your 16 GB of memory with room left for Windows.

| # | Name to type in LM Studio search | Pick this exact entry | Download size | Why |
|---|---|---|---|---|
| 1 | `qwen3.5 9b` | **qwen/qwen3.5-9b** | about 7.0 GB | **Your main model.** Best balance of smarts, speed and tool use (it searches Kiwix best in Part 4). |
| 2 | `gemma 4 12b` | **google/gemma-4-12b-qat** | about 7.4 GB | **Second opinion.** A different company's model with a different knowledge base. Ask both when an answer matters. |
| 3 | `qwen3.5 4b` | **qwen/qwen3.5-4b** | about 3.75 GB | **Small backup.** Fast, and works on a weaker computer or when the laptop is struggling. |
| 4 (optional) | `medgemma 4b` | **medgemma-4b-it** (from lmstudio-community), choose **Q4_K_M** | about 2.5 GB | Medical-trained model from Google. It is older (based on Gemma 3), so treat it as a helper, not a doctor. |

For each model:

1. In **LM Studio**, look at the narrow bar of icons on the far left. Click the **magnifying-glass icon** (called **Discover** or **Search**). You can also press **Ctrl + Shift + M**.
2. Click the search box at the top, type the name from the table (for example `qwen3.5 9b`), and wait a second.
3. In the results, click the entry that matches the "Pick this exact entry" column.
4. On the right you will see a **Download** button with a size next to it (about the size in the table). Click **Download**.
5. You can start the next model straight away. Downloads queue up. To watch progress, click the **download arrow** icon in the bottom-left corner.

**You should see:** each download reach 100% and say it is complete. Then click the **folder / "My Models"** icon in the left bar. All of your models should be listed there.

*About the "-qat" Gemma version: QAT means Google trained it to stay accurate after being shrunk to 4-bit. It is the same size as the regular one and should give slightly better answers.*

*Models that look tempting but are too big for 16 GB:* Gemma 4 26B-A4B (15.6 GB), Qwen3.5 27B (17 GB), Qwen3.5 35B-A3B (21 GB), Qwen3.6/3.8 27B. They would leave no memory for Windows. Keep them in mind for a future laptop with 32 GB or more.

### Step 1.3 — Load a model and set its memory size (5 minutes)

1. In **LM Studio**, click the **speech-bubble icon (Chat)** at the top of the left icon bar.
2. At the very top-centre of the window, click the bar that says **Select a model to load** (or press **Ctrl + L**).
3. Click **qwen3.5-9b**. Before it loads, turn on the switch called **Manually choose model load parameters**, or click the small **gear / settings** arrow next to the model name. A settings panel opens.
4. Find **Context Length**. Click the number and type `8192`.
5. Leave **GPU Offload** at whatever LM Studio picks by default.
6. If you see a checkbox like **Remember settings for this model**, tick it.
7. Click **Load Model**.

**You should see:** a progress bar, then the model name appears at the top of the chat window with no warning.

*Chosen number: 8192 for Context Length.* This is how much text (your question, any articles, and the answer) the AI can hold at once. Roughly 8192 = 6,000 words. It is a safe starting guess, not a measured value. **A quick experiment would pick this better** (see "Tests to run later"). Bigger numbers use more memory and slow things down, and too big can crash the model on 16 GB.

### Step 1.4 — Test a question (2 minutes)

1. In the **LM Studio** chat window, click the box at the bottom that says **Type a message…**
2. Type: `How do I purify creek water for drinking if I have no filter?` and press **Enter**.

**You should see:** the answer appear word by word. Expect it to be slow, roughly a few words per second on this laptop. The first answer is the slowest. If the model shows a "Thinking" section first, that is normal. Qwen3.5 and Gemma 4 can reason step by step before answering.

### Step 1.5 — Turn on LM Studio's local server, needed by AnythingLLM (2 minutes)

1. In **LM Studio**, click the **Developer** icon in the left bar. It looks like a terminal box `>_` or a green/grey console.
2. At the top of that page, flip the switch labelled **Start server** (it may say **Status: Stopped**) so it is **on**.
3. Click **Settings** on that same page (a gear or a "Server Settings" button). Make sure **Just-in-Time Model Loading** (or "JIT model loading") is **on**. This lets AnythingLLM wake a model by itself.
4. Do **not** turn on **Serve on Local Network**. You do not need it, and leaving it off keeps the AI private to this laptop.

**You should see:** **Status: Running** and an address that ends in `:1234`, such as `http://127.0.0.1:1234`.

*LM Studio must be open, with this server running, whenever you use AnythingLLM.*

---

## Part 2 — Kiwix and the offline library

### Step 2.1 — Download and unpack Kiwix Desktop (5 minutes)

1. Open **Microsoft Edge**. Click the address bar, type `kiwix.org/en/applications` and press **Enter**.
2. Find **Windows** and click the download for **Kiwix Desktop** (version 2.5.1 or newer). It downloads as a **.zip** file, probably named like `kiwix-desktop_windows_x64...zip`. **Do not** pick "Kiwix JS" or the Microsoft Store version. Those are a different app.
3. Open **File Explorer** → **Downloads**. Right-click the Kiwix .zip → **Copy**. Go to `C:\OfflineAI\Installers` → right-click an empty area → **Paste**.
4. Back in **Downloads**, right-click the Kiwix .zip → **Extract All…**. In the box that appears, click **Browse…**, go to `C:\OfflineAI\Kiwix`, click **Select Folder**, then click **Extract**.
5. Open `C:\OfflineAI\Kiwix`. You may see one more folder inside; if so, open it. Find **kiwix-desktop.exe** (the icon is a small orange/black Kiwix logo). Right-click it → **Show more options** → **Send to** → **Desktop (create shortcut)**.
6. Double-click the new **Kiwix** shortcut on your desktop. If a blue "Windows protected your PC" box appears, click **More info** → **Run anyway**.

**You should see:** the Kiwix window open with a library area that is empty so far.

*Why the zip and not an installer: the zip version is "portable". The whole program lives in one folder, so the copy on your backup SSD will run on any Windows computer without installing.*

### Step 2.2 — Point Kiwix at your Library folder (2 minutes)

1. In **Kiwix**, click the **three-line menu (≡)** or the **gear icon** in the top-right corner, then click **Settings**.
2. Find **Download directory**. Click **Browse** (or the folder icon) next to it, go to `C:\OfflineAI\Library`, and click **Select Folder**.
3. If there is a **Monitor directory** option, set it to the same folder: `C:\OfflineAI\Library`.
4. Close the Settings tab.

**You should see:** `C:\OfflineAI\Library` written next to Download directory.

### Step 2.3 — Download the library files (OVERNIGHT: 100+ GB)

**This is the long one. Start it in the evening, keep the laptop plugged in, and let it run overnight.** The full Wikipedia alone is about 100–120 GB. That takes about 2–3 hours on fast internet (100 Mbit) and 9+ hours on slow internet (25 Mbit).

**How to download each one inside Kiwix (the recommended way, since it can pause and resume):**

1. In **Kiwix**, click the **library icon** in the top-left (it looks like books on a shelf), or go to the library page.
2. On the left, click **Online Files**, or the tab that lists files you can download. (The other tab, **Local Files**, shows what you already have.)
3. In the **search box** at the top, type the search words from the table below.
4. Find the entry with the matching name and check the size shown (the size Kiwix shows is the real one; the sizes below are approximate).
5. Click **Download** next to it. If Kiwix offers a choice, pick the one marked **maxi** / **all**. That is the full version with pictures.
6. Repeat for the next item. Several can download at once.

**Download in this order (most important first):**

| Order | Type in Kiwix search | Pick the entry whose file name starts with | Approx. size | What it is |
|---|---|---|---|---|
| 1 | `medicine` | `wikipedia_en_medicine_maxi` | 1.7 GB | Wikipedia's medical articles only. Small and fast to search. |
| 2 | `mdwiki` | `mdwiki_en_all_maxi` (shown as **WikiMed** / **MDWiki**) | 2.1 GB | Doctor-reviewed medical encyclopedia |
| 3 | `wikem` | `wikem_en_all_maxi` | 0.36 GB | Emergency-medicine quick reference (WikEM) |
| 4 | `ifixit` | `ifixit_en_all` | 3.3 GB | Repair guides for tools, vehicles and electronics |
| 5 | `post-disaster`, then `water`, then `food preparation`, then `knots` | `zimgit-post-disaster_en`, `zimgit-water_en`, `zimgit-food-preparation_en`, `zimgit-knots_en` | about 0.75 GB for all four | Practical survival manuals (water, food, shelter, knots) |
| 6 | `Home Improvement` | `diy.stackexchange.com_en_all` | 1.9 GB | DIY / home repair Q&A |
| 7 | `Engineering` | `engineering.stackexchange.com_en_all` | under 1 GB (check) | Engineering Q&A |
| 8 | `Electrical Engineering` | `electronics.stackexchange.com_en_all` | 4.0 GB | Electronics and wiring Q&A |
| 9 | `Gardening` | `gardening.stackexchange.com_en_all` (Gardening & Landscaping) | about 1 GB (check) | Growing food |
| 10 | `Outdoors` | `outdoors.stackexchange.com_en_all` (The Great Outdoors) | under 1 GB (check) | Camping, survival, navigation |
| 11 | `Seasoned Advice` or `cooking` | `cooking.stackexchange.com_en_all` | under 1 GB (check) | Cooking and food storage |
| 12 | `Amateur Radio` | `ham.stackexchange.com_en_all` | 0.07 GB | Radio communication when phones are down |
| 13 | `Motor Vehicle` or `mechanics` | `mechanics.stackexchange.com_en_all` | about 1 GB (check) | Car and engine repair |
| 14 | `Wikibooks` | `wikibooks_en_all_maxi` | several GB (check) | Free textbooks and how-to books |
| 15 | **OVERNIGHT** `wikipedia` | `wikipedia_en_all_maxi` (English, "all", maxi = with pictures) | about 100–120 GB | All of English Wikipedia with images |
| 16 | **OVERNIGHT, optional, later** `gutenberg` | `gutenberg_en_all` | about 206 GB | Project Gutenberg: about 70,000 public-domain books, including old farming, craft and medical manuals |

*Items 7–14 marked "check": I could not confirm the current size from Kiwix's servers. Use the size Kiwix shows.*
*Space check: items 1–15 come to about 135 GB, plus 20 GB of models, which leaves about 525 GB free. Adding Gutenberg (item 16) leaves about 320 GB free. Your backup SSD then needs to be **1 TB**. Without Gutenberg, 500 GB would still be tight, so buy 1 TB either way.*

**If a download inside Kiwix keeps failing (backup method, using the browser):**

1. Open **Microsoft Edge**, type `library.kiwix.org` in the address bar and press **Enter**.
2. Type the search words from the table in the search box on that page.
3. Click the book, then click **Download**. Choose the **direct download** link (a file ending in `.zim`).
4. When Edge asks where to save, pick `C:\OfflineAI\Library`. If it saves to Downloads instead, move the file to `C:\OfflineAI\Library` with File Explorer when it finishes.
5. In **Kiwix**, open the library page → **Local Files**. If the file does not show up, click the **≡ menu** → **Open file** and choose the `.zim` file from `C:\OfflineAI\Library`.

**You should see:** in **Kiwix** → **Local Files**, every finished book with its picture. Clicking one opens it like a website.

### Step 2.4 — Test the library (2 minutes)

1. In **Kiwix**, click **Local Files**, then click **WikiMed / mdwiki**.
2. Click the search box at the top of the article window, type `tourniquet` and press **Enter**.

**You should see:** a list of matching articles. Click one and it opens with text and pictures.

---

## Part 3 — AnythingLLM: chat with your own PDFs

### Step 3.1 — Download and install AnythingLLM (5 minutes)

1. Open **Microsoft Edge**, type `anythingllm.com/desktop` in the address bar and press **Enter**.
2. Click the **Windows** download. Choose the normal (x64) version, `AnythingLLMDesktop.exe`, **not** the "Arm64" one.
3. In **File Explorer** → **Downloads**, right-click `AnythingLLMDesktop.exe` → **Copy**, go to `C:\OfflineAI\Installers`, and **Paste** it there.
4. Back in **Downloads**, double-click `AnythingLLMDesktop.exe`. If a blue "Windows protected your PC" box appears, click **More info** → **Run anyway**.
5. When asked who to install for, choose **Only for me / Current User**. AnythingLLM's own guide warns against "all users".
6. Click through with **Next** / **Install** / **Finish**. The first start can take 1–2 minutes.

**You should see:** an AnythingLLM welcome screen with a **Get started** button.

### Step 3.2 — Connect AnythingLLM to LM Studio (5 minutes)

**First, make sure LM Studio is open and its server is running.** If you are not sure, do this:

1. Open **LM Studio**.
2. Click the **Developer** icon in the left bar.
3. Flip the switch labelled **Start server** to **on**.
4. Check that it says **Status: Running**.

**Then, in AnythingLLM:**

1. Click **Get started**.
2. On the **LLM Preference** screen, scroll through the list and click **LM Studio**. **Do not** choose the default "AnythingLLM" provider; that one would download a second copy of a model.
3. In **LM Studio Base URL**, check that it says `http://localhost:1234/v1`. AnythingLLM often fills this in by itself. If it is blank, click the box and type it exactly:

   ```
   http://localhost:1234/v1
   ```

4. In **LM Studio Model** (or "Chat Model Selection"), click the dropdown and choose **qwen3.5-9b**. If the list is empty, the LM Studio server is not running. Go back to LM Studio and flip **Start server** on.
5. In **Token context window** (or "Max Tokens"), type `8192`, the same number as in LM Studio.
6. Click the **→ arrow** (or **Next**).
7. On **Embedding Preference**, leave it on **AnythingLLM Embedder** (the built-in one) and click **→**.
8. On **Vector Database**, leave it on **LanceDB** (the built-in one) and click **→**.
9. On the privacy / data handling page, click **→**. On the survey page, click **Skip Survey**.
10. When asked to create your first workspace, type `Homestead Reference` and press **Enter**.

**You should see:** the main AnythingLLM screen with **Homestead Reference** listed on the left.

*If you skipped onboarding or need to change this later:* click the **wrench / Settings icon** at the bottom-left of AnythingLLM → **AI Providers** → **LLM**. Choose **LM Studio**, fill in the same fields as above, and click **Save changes**.

### Step 3.3 — Add your PDFs (5 minutes + embedding time; MUST be done while online the first time)

**Important:** the built-in "embedder" (the part that indexes your PDFs) downloads a small 25 MB file the **first time** you add a document. Do your first PDF upload **with Wi-Fi on**. After that it works offline.

1. Copy the PDFs you want (manuals, first-aid guides, plant guides, equipment manuals) into `C:\OfflineAI\Documents` using **File Explorer**. This keeps the originals in one place for backup.
2. In **AnythingLLM**, hover over **Homestead Reference** on the left and click the small **upload icon (↑ arrow)** next to it.
3. A **Documents** window opens. Click the area that says **Click to upload or drag and drop**, go to `C:\OfflineAI\Documents`, select your PDFs (hold **Ctrl** and click to select several), and click **Open**.
4. Wait until each file appears in the **left** list ("My Documents").
5. Tick the checkbox next to each file you want, then click **Move to Workspace**.
6. Click **Save and Embed** at the bottom.
7. Wait. A 100-page PDF may take a minute or more on this laptop. When it is finished, close the Documents window with the **X**.

**You should see:** the files listed under **Homestead Reference**, with no red error messages.

*Scanned PDFs (photos of pages, no selectable text) may index as blank. To check, open the PDF and try to highlight a word. If you cannot, the AI cannot read it either.*

*Chosen numbers: AnythingLLM's defaults for **Text Chunk Size** (about 1000 characters) and **chunk overlap** (about 20) are left as they are.* They control how PDFs are cut into pieces for searching. **A quick experiment would be better than guessing** (see "Tests to run later"). Change them only if answers keep missing information you know is in a PDF.

### Step 3.4 — Ask a question about your PDFs (2 minutes)

1. In **AnythingLLM**, click **Homestead Reference** on the left, then click **New Thread** (if shown).
2. Click the message box at the bottom, type a question that one of your PDFs answers, and press **Enter**.

**You should see:** an answer, with a **Citations** / **Sources** section underneath naming the PDF it used. Click a citation to see the exact passage.

*Optional setting:* click the **gear icon** next to **Homestead Reference** → **Chat Settings** → **Chat mode**. Pick **Query** if you want the AI to answer *only* from your PDFs (it will say "no relevant information" instead of guessing). **Chat** (the default) mixes your PDFs with the model's general knowledge. Click **Update workspace** to save.

---

## Part 4 (optional) — Let the AI search the Kiwix library

### Honest summary first

- **Kiwix files (.zim) cannot be uploaded into AnythingLLM.** No common "chat with documents" tool can index a 100 GB Wikipedia file, and trying to index it would take weeks on this laptop.
- **The working approach (October 2026):** a small add-on called **openzim-mcp** (version 3.4.0, released 25 Oct 2026) gives the AI a "search the library" tool. You add it to **LM Studio** (not AnythingLLM). When you ask a question, the model can search your .zim files, read the matching article and answer from it.
- **Limits:** it depends on the model deciding to use the tool, and small models sometimes skip it or search badly. Each article read uses up the model's memory (context length), so answers get slower. It needs **three typed commands**, the only command-line part of this guide. **If this part gives trouble, skip it.** Kiwix on its own (Part 2) still works fully. In that case, look things up in Kiwix and paste the relevant paragraph into LM Studio to have it explained.

### Step 4.1 — Install the "uv" helper (2 minutes, needs internet)

1. Press the **Windows key**, type `PowerShell`, and click **Windows PowerShell** (the normal one, not "as administrator").
2. A dark blue or black window opens with a blinking cursor. Click inside it, type (or paste with right-click) exactly this, then press **Enter**:

   ```
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

3. Wait until it prints a line saying everything is installed (it mentions `uv` and `uvx` and a folder ending in `.local\bin`).
4. **Close the PowerShell window** with the **X** in the top-right corner. This matters, because the next command only works in a fresh window.

**You should see:** a message like "everything's installed!" before you close it.

### Step 4.2 — Install openzim-mcp (2 minutes, needs internet)

1. Press the **Windows key**, type `PowerShell`, and click **Windows PowerShell** to open a **new** window.
2. Type exactly this and press **Enter**:

   ```
   uv tool install openzim-mcp
   ```

3. Wait. It downloads Python and the add-on by itself, which can take a minute.

**You should see:** a line saying `Installed 1 executable: openzim-mcp`.

### Step 4.3 — Find where it was installed (1 minute)

1. In the **same PowerShell window**, type exactly this and press **Enter**:

   ```
   uv tool dir --bin
   ```

2. It prints a folder path, most likely `C:\Users\<your name>\.local\bin`. Write this down exactly.
3. Close PowerShell.

**You should see:** one line containing a folder path.

### Step 4.4 — Add it to LM Studio (5 minutes)

1. Open **LM Studio**, click the **speech-bubble (Chat)** icon in the left bar, and load **qwen3.5-9b**. Click the top bar **Select a model to load**, then click **qwen3.5-9b**.
2. On the **right-hand side** of the chat window there is a panel with tabs. Click the **Program** tab. If you cannot see the panel, click the small **sidebar icon** in the top-right corner to open it.
3. Click **Install**, then click **Edit mcp.json**. A text editor opens inside LM Studio.
4. Select everything in that editor (**Ctrl + A**) and delete it (**Delete** key). Then type or paste the text below. **Replace `YOURNAME`** with your Windows user name, matching the path from Step 4.3. Note the **double backslashes `\\`**; they are required.

   ```
   {
     "mcpServers": {
       "kiwix-library": {
         "command": "C:\\Users\\YOURNAME\\.local\\bin\\openzim-mcp.exe",
         "args": ["C:\\OfflineAI\\Library"]
       }
     }
   }
   ```

5. Press **Ctrl + S** to save (or click **Save**).
6. Back in the **Program** tab, you should now see **kiwix-library** listed. Make sure its switch is **on**.

**You should see:** **kiwix-library** with a green or "on" state and a tool named `zim_query` under it. If it shows a red error, the path in "command" is wrong. Compare it letter by letter with what Step 4.3 printed.

### Step 4.5 — Test it (5 minutes)

1. In the **LM Studio** chat box, type: `Use the kiwix library to look up how to treat a second-degree burn, and tell me which article you used.` Press **Enter**.
2. LM Studio will pop up a box asking to allow the tool call **zim_query**. Click **Allow** (or "Allow once"). If there is an "Always allow for this tool" option, you can tick it.

**You should see:** the model call the tool (a small grey "tool call" box appears in the chat), then an answer that names a WikiMed or Wikipedia article. If it answers without calling the tool, start your question with "Search the kiwix library for…".

*Use **qwen3.5-9b** for this. It handles tools best of your models. The 4B backup model often struggles with tools.*

---

## Part 5 — Prove it all works with Wi-Fi OFF (15 minutes)

1. Make sure all downloads in **Kiwix** and **LM Studio** are finished (no progress bars).
2. Turn off the internet: press **Windows key + A** to open Quick Settings, and click the **Airplane mode** tile so it is highlighted. (Or click the **Wi-Fi** tile so it turns grey.)
3. Check: the Wi-Fi icon at the bottom-right of the taskbar now shows an airplane, or a globe with a line through it.
4. **Restart the laptop** (Start → Power → **Restart**) so nothing is "remembered" from when it was online. After it restarts, check that Airplane mode is still on.

Now test each piece:

| Test | Where | What to do | It worked if… |
|---|---|---|---|
| A. AI model | **LM Studio** → Chat | Load **qwen3.5-9b**, ask "What are signs of dehydration in a child?" | It answers. |
| B. Backup model | **LM Studio** → Chat | Click the top bar, load **qwen3.5-4b**, ask the same question | It answers, faster. |
| C. Library | **Kiwix** | Open **mdwiki**, search `dehydration` | Articles open with pictures. |
| D. Big library | **Kiwix** | Open **Wikipedia**, search `water well` | Articles open. |
| E. Your PDFs | **LM Studio** Developer tab: **Start server** on. Then **AnythingLLM** → Homestead Reference | Ask a question that one of your PDFs answers | Answer with a citation to your PDF. |
| F. AI searching library (only if you did Part 4) | **LM Studio** → Chat, model **qwen3.5-9b** | "Search the kiwix library for how to splint a broken wrist." Click **Allow** | It names an article it found. |

If all of them pass, everything is truly offline. Turn **Airplane mode** off again when you are done.

**If test E fails:** LM Studio's server probably was not running. Open **LM Studio** → **Developer** icon → flip **Start server** on → wait for **Status: Running** → try again in AnythingLLM.

---

## Part 6 — Back up to the portable SSD

### Where everything lives on the laptop

| What | Folder | Approx. size |
|---|---|---|
| AI models | `C:\Users\<your name>\.lmstudio\models` | about 20 GB |
| Kiwix program | `C:\OfflineAI\Kiwix` | under 1 GB |
| Kiwix library files (.zim) | `C:\OfflineAI\Library` | about 135 GB (about 340 GB with Gutenberg) |
| Your original PDFs | `C:\OfflineAI\Documents` | depends |
| Installers (LM Studio, Kiwix, AnythingLLM) | `C:\OfflineAI\Installers` | about 1–2 GB |
| AnythingLLM data (workspaces, indexed PDFs, chats) | `C:\Users\<your name>\AppData\Roaming\anythingllm-desktop\storage` | depends |
| LM Studio Kiwix tool settings (mcp.json) | `C:\Users\<your name>\.lmstudio\mcp.json` | tiny |

### Step 6.1 — Check the SSD can hold big files (2 minutes; do this BEFORE copying)

1. Plug the SSD into the laptop. Open **File Explorer** → click **This PC** in the left panel.
2. Right-click the SSD (for example "Samsung T7" or "USB Drive (D:)") → **Properties**.
3. Look at **File system**.
   - **exFAT** or **NTFS**: good. Go to Step 6.2.
   - **FAT32**: this **cannot** hold files over 4 GB, and your Wikipedia file is about 100 GB. You must reformat it. **This erases everything on the SSD.** Close Properties, right-click the SSD → **Format…** → set **File system** to **exFAT** → click **Start** → **OK**.

**You should see:** "File system: exFAT" (or NTFS). exFAT is best because it also works on Mac and Linux computers.

### Step 6.2 — Close the apps

1. Close **AnythingLLM**. Right-click its icon in the bottom-right taskbar tray (click the **^** arrow to see hidden icons) → **Quit**.
2. Close **LM Studio**. Right-click its tray icon → **Quit** (closing the window alone may leave it running).
3. Close **Kiwix**.

### Step 6.3 — Copy everything (1–3 hours; can run while you do other things)

1. Open **File Explorer**, click the SSD in the left panel, and create a folder on it called `OfflineAI-Backup` (right-click → **New** → **Folder**).
2. **Copy the main folder:** in File Explorer, go to `C:\`. Right-click **OfflineAI** → **Copy**. Open the SSD → **OfflineAI-Backup** → right-click an empty area → **Paste**.
3. **Copy the AI models:** click the File Explorer **address bar** (the long bar at the top showing the folder path), type `%USERPROFILE%\.lmstudio` and press **Enter**. Right-click the **models** folder → **Copy**. Go to the SSD → **OfflineAI-Backup** → right-click → **Paste**.
4. **Copy the Kiwix tool settings (only if you did Part 4):** in that same `.lmstudio` folder, right-click **mcp.json** → **Copy** → paste into the SSD's **OfflineAI-Backup**.
5. **Copy AnythingLLM data:** click the File Explorer **address bar**, type `%APPDATA%\anythingllm-desktop` and press **Enter**. Right-click the **storage** folder → **Copy**. On the SSD, inside **OfflineAI-Backup**, create a new folder called `AnythingLLM`, open it, and **Paste**.
6. Wait until all copy windows finish. Do not unplug the SSD while copying.
7. When finished, click the **^** arrow in the bottom-right taskbar → the USB/drive icon → **Eject** your SSD. Unplug it once Windows says it is safe.

**You should see on the SSD:** `OfflineAI-Backup` containing `OfflineAI` (with Documents, Installers, Kiwix, Library), `models`, `AnythingLLM\storage`, and (optionally) `mcp.json`.

### Step 6.4 — Check the backup actually opens (5 minutes)

1. Plug the SSD back in. In **File Explorer**, open the SSD → **OfflineAI-Backup** → **OfflineAI** → **Kiwix** (and the folder inside it if there is one). Double-click **kiwix-desktop.exe**.
2. In Kiwix, click the **≡ menu** → **Open file**, go to the SSD → **OfflineAI-Backup** → **OfflineAI** → **Library**, and open the **mdwiki** file.

**You should see:** the medical wiki open straight from the SSD. That proves the library is usable on any Windows computer.

### Restoring on another computer, in short

- **Library:** run `kiwix-desktop.exe` from the SSD. No install needed.
- **AI:** install LM Studio from the SSD's `Installers` folder. Then in LM Studio click the **folder / My Models** icon → find **Models Directory** → **Change…** → choose the SSD's `OfflineAI-Backup\models` folder.
- **AnythingLLM:** install it from `Installers`, open it once, **Quit** from the tray, then copy the SSD's `AnythingLLM\storage` folder over `%APPDATA%\anythingllm-desktop\storage`.
- *I have not tested restore. See "Tests to run later".*

**Redo the backup** every time you add new library files or PDFs. Copying only the new files is enough.

---

## Numbers I chose (not measured)

| Number | Where | Could an experiment pick it better? |
|---|---|---|
| Context Length 8192 | LM Studio Step 1.3, AnythingLLM Step 3.2 | **Yes.** Load qwen3.5-9b at 4096 / 8192 / 16384 and, for each, time one Kiwix-tool answer and watch memory in Task Manager. Pick the biggest that doesn't slow to a crawl or crash. |
| Chunk size about 1000 / overlap about 20 (AnythingLLM defaults) | Step 3.3 | **Yes.** Write 10 questions whose answers you know are in your PDFs, and check how many get the right citation at the default vs. a smaller chunk (e.g. 500). |
| Download order of ZIM files | Step 2.3 | Not an experiment, a judgment: medical and practical first, small before large. |
| 1 TB backup SSD | Part 6 | No. Simple arithmetic from the sizes above. |

---

## Tests to run later

1. **Speed test:** time how many words per second each model gives on the same question (plugged in vs. on battery), so you know which model is usable in a power cut.
2. **Context length test:** the experiment described in "Numbers I chose" above.
3. **Accuracy check:** ask 10 medical/practical questions and compare each model's answer against WikiMed/Kiwix. Note which model is more often wrong. Do not trust either model blind.
4. **Kiwix tool reliability (Part 4):** in 10 questions, how often does qwen3.5-9b actually call `zim_query`, and does it find the right article in the 100 GB Wikipedia (search speed in that file is untested)?
5. **PDF retrieval test:** the experiment described in "Numbers I chose" above.
6. **Restore test:** on a different Windows computer, with Wi-Fi off, restore from the SSD and run Part 5's tests.
7. **Power test:** how long the laptop runs a model on battery, which feeds into solar/battery sizing for the homestead.
8. **Scanned-PDF test:** whether AnythingLLM can read a scanned (image-only) PDF; if not, those need converting to text separately.

## Possible inaccuracies

- **UI labels and icons are version-dependent.** Button names (Discover, Developer, Program tab, "Edit mcp.json", "Manually choose model load parameters", "Move to Workspace", "Save and Embed", Kiwix "Online Files") come from current documentation and guides, some written for older versions. LM Studio 0.4.x has redesigned parts of its interface, so names or icon positions may differ slightly.
- **Kiwix sizes:** I could not reach Kiwix's file server directly. Sizes come from a homelab project dated 22 Oct 2026 (medicine 1.7 GB, mdwiki 2.1 GB, WikEM 357 MB, iFixit 3.3 GB, DIY 1.9 GB, Electronics 4.0 GB, Amateur Radio 74 MB, Gutenberg 206 GB, zimgit set about 750 MB) and guides from 2026 (Wikipedia maxi "about 100 GB"). Sizes marked "check" are unverified. Trust what Kiwix shows.
- **Kiwix Windows download:** the exact file name and whether it is still a zip (vs. an installer) is not confirmed. The latest version I found is 2.5.1. Kiwix's website still shows older wording.
- **Model choice:** Qwen3.5-9B and Gemma-4-12B are the strongest models in the 7–14B range listed in LM Studio's catalog as of today. Community benchmarks put Qwen3.5-9B ahead on 5 of 8 tests. I found **no medical-specific comparison** of the two. Newer models (e.g. "Qwen3.8", "Flint", "Muse Glimmer", "Nemotron 3.5") are all too large for 16 GB. "-qat" meaning quantization-aware training is based on Gemma 3's naming, not confirmed on the Gemma 4 page. MedGemma 4B is based on the older Gemma 3 and comes under Google's Health AI terms.
- **Speed on this laptop:** "a few words per second" is an estimate for a 9B model at 4-bit on an i7-1360P with Iris Xe. Not measured.
- **openzim-mcp:** confirmed version 3.4.0 (25 Oct 2026), needs Python 3.12+ (uv provides it), and libzim has Windows builds. **Not confirmed:** that it runs cleanly on Windows with LM Studio specifically (its docs only show Claude Desktop), the `.exe` path from `uv tool install`, Windows folder path handling, and search speed in a 100 GB Wikipedia file. Also not confirmed: the tool-permission popup wording, and the exact location of `mcp.json`.
- **AnythingLLM offline:** its built-in embedder downloads a 25 MB file on first use (confirmed). I am assuming nothing else needs internet afterwards. Part 5 test E checks this.
- **AnythingLLM data folder:** `%APPDATA%\anythingllm-desktop\storage` is from the official Windows install page (v1.19.0).
- **Restoring models to another PC** by pointing LM Studio's Models Directory at the SSD is expected to work, but has not been tested.

---

## Sources

- LM Studio download (v0.4.26): https://lmstudio.ai/download
- LM Studio model catalog: https://lmstudio.ai/models
- Gemma 4 in LM Studio (sizes): https://lmstudio.ai/models/gemma-4
- Qwen3.5 in LM Studio (sizes): https://lmstudio.ai/models/qwen3.5
- MedGemma 4B GGUF: https://huggingface.co/lmstudio-community/medgemma-4b-it-gguf
- Qwen3.5-9B vs Gemma-4-12B benchmarks: https://aiproductivity.ai/news/qwen35-9b-vs-gemma-4-12b-benchmark-results/
- LM Studio MCP docs: https://lmstudio.ai/docs/app/mcp
- LM Studio server docs: https://lmstudio.ai/docs/developer/core/server
- LM Studio basics: https://lmstudio.ai/docs/app/basics
- Kiwix desktop releases (2.5.1): https://github.com/kiwix/kiwix-desktop/releases
- Kiwix applications page: https://kiwix.org/en/applications/
- ZIM sizes (Oct 2026 homelab library list): https://github.com/lfprocks/homelab/pull/388
- Kiwix/ZIM guide (Aug 2026): https://www.bigiron.cc/guides/kiwix-and-zim-offline-mirrors-of-wikipedia-and-stack-exchange
- Kiwix guide (Feb 2026): https://jeremymax.com/blog/kiwix-offline-knowledge
- openzim-mcp (v3.4.0): https://pypi.org/project/openzim-mcp/ and https://github.com/cameronrye/openzim-mcp
- libzim Windows wheels: https://pypi.org/project/libzim/
- uv installer: https://docs.astral.sh/uv/getting-started/installation/
- AnythingLLM Windows install (v1.19.0, storage path): https://docs.anythingllm.com/installation-desktop/windows
- AnythingLLM + LM Studio: https://docs.anythingllm.com/setup/llm-configuration/local/lmstudio
- AnythingLLM built-in embedder: https://docs.anythingllm.com/setup/embedder-configuration/local/built-in
- AnythingLLM MCP: https://docs.anythingllm.com/mcp-compatibility/desktop
- AnythingLLM + LM Studio walkthrough (2024, older UI): https://samsclass.info/ML/proj/ML128.htm
