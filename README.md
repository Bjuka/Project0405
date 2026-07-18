````markdown
# Project0405

**Dedicated to Ma Madam 🌻🌻**

A local AI assistant capable of desktop automation, browser automation, computer vision, local memory, and code generation while running primarily on local models.

---

## Features

- 🤖 Local AI Assistant (Ollama)
- 🖥️ Desktop Automation
- 🌐 Browser Automation
- 👁️ Computer Vision (GoClick)
- 🧠 Local Memory
- 💻 Code Generation
- 🔒 Offline Support

---

## Tech Stack

- Python 3.13+
- Ollama
- Transformers
- PyTorch
- Hugging Face
- OpenCV
- PyAutoGUI

---

## Requirements

- Python 3.10 or newer (3.13 recommended)
- Ollama installed and added to your PATH
- CUDA 12.8 (optional, for NVIDIA GPU acceleration)

---

## GoClick Model

The GoClick model is currently hosted on **Kaggle** because I'm having issues logging into Hugging Face. Once the issue is resolved, I'll migrate the model to Hugging Face.

Until then, download it from:

**GoClick-Base:**  
https://www.kaggle.com/datasets/teddbans/goclick-base

The model is not included in this repository because it exceeds GitHub's file size limit.

### 1. Install the Kaggle API

```bash
pip install kaggle
```

### 2. Create a Kaggle API Token

1. Go to https://www.kaggle.com/settings
2. Scroll to **API**
3. Click **Create New Token**
4. A file named `kaggle.json` will be downloaded.

### 3. Place the API Token

#### Windows

Copy `kaggle.json` to:

```text
C:\Users\<YOUR_USERNAME>\.kaggle\
```

#### Linux / macOS

```text
~/.kaggle/
```

### 4. Download the GoClick Model

```bash
kaggle datasets download -d teddbans/goclick-base
```

### 5. Extract the ZIP

Extract the downloaded ZIP so your project structure looks like this:

```text
Project0405/
│
├── Goclick/
│   └── GoClick-Base/
│       ├── config.json
│       ├── model.safetensors
│       ├── tokenizer.json
│       ├── generation_config.json
│       └── ...
```

### 6. Run Project0405

```bash
python main.py
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Project0405.git
cd Project0405
```

Create a virtual environment:

```bash
python -m venv automation-env
```

Activate it.

### Windows

```bash
automation-env\Scripts\activate
```

### Linux / macOS

```bash
source automation-env/bin/activate
```

Install the dependencies:

```bash
python install.py
```

or manually:

```bash
pip install -r requirements.txt
```

---

# Ollama Models

Project0405 currently uses:

```text
qwen2.5-coder:7b
qwen2.5vl:7b
```

If they are not already installed:

```bash
ollama pull qwen2.5-coder:7b
ollama pull qwen2.5vl:7b
```

---

# GoClick

GoClick is required for computer vision.

After downloading, place the model here:

```text
Project0405/
└── Goclick/
    └── GoClick-Base/
```

The folder should contain files similar to:

```text
config.json
model.safetensors
generation_config.json
tokenizer.json
tokenizer_config.json
vocab.json
...
```

> **Note:** The GoClick model is intentionally excluded from this repository because it exceeds GitHub's file size limit.

---

# Running

```bash
python main.py
```

---

# Current Modules

- Brain
- Dispatcher
- Desktop
- Browser
- Vision
- Memory

---

# Project Structure

```text
Project0405/
│
├── brain.py
├── browser.py
├── config.py
├── desktop.py
├── dispatcher.py
├── install.py
├── main.py
├── memory.py
├── vision.py
│
├── prompts/
├── tests/
│
├── requirements.txt
├── README.md
└── setup.bat
```

---

# License

This project is licensed under the MIT License.

---

# Tribute

```text
                                                                                                                                       
                                                                                                                                       
                                                                                                                                       
                                                                  .                                                                    
                                                              =@@%#*%*=+-=:.-#@#%#***+#@@%*-%%@%                                       
                                                            .@@#%#*@+%-++..=:.+#####%##**@%#*##@#=                                     
                                                           -@@*%#%%+@@@%-..-.*@@@%%##***+=#%****#*=                                    
                                                          -@#*%###@@@:  *@@@@%#%@@@@@@@#+=-*%*+*%%*-                                   
                                                         *%+#@##%@@+. +@@@#*######%%##%@%=-=%@=-+*=-:-                                 
                                                        #%*%@#*#@@:: #@%*==-----=+**++=+@%-:+%**=##:-:                                 
                                                        %**%@*#%@#---@@#+===--=-=-=++++++@- .**+=-=# .-                                
                                                      .#**#%#+%%@++ =#@+++=-=-=========-:@%: .+-=:.#+ .-                               
                                                      *%****##%@@+% :.%++===--=-:---=++==+@.=:=+*.. +*.:-                              
                                                     .#++**+#%%@@=....@#++===------=--=+:.@%. -.+- .:+*::                              
                                                     #*+*++**%#@@= +: %=--::::.:---:-----..@- . -.:.* -##:                             
                                                     %*+*+*+*@%@@-.+.**-........ ..:-:..:..@+ :=.==-.+.=#%-                            
                                                    %*++*++=%@%@@..@@@@@@@@#*:-:.::..:*@@@@@= :*::.+.:- =%*                            
                                                   %**++***#@%%@@ :-.   .:*#@%+=---..:-:..:**  --+:.*-.- -@@.                          
                                                  =#+*+***####@@*.-#@@@@=: =--====: .==%@@@@@-.=-+=- *--=  #%                          
                                                  *#*#*++*%**%@@*=#@%  @@-*@@@%%%+. =*@@  **@#  +=::= --=*= -#                         
                                                 *@%##*+#%#+#@@%#*@@@@. @@#+=%%@@#= +*=@@@%-+@+.-@=*:=.-+ #@=                          
                                                =%%#***#%*+*@@%#%==+###+:..-*#%@%+:..*-.:----%+: ==-+ -..=..@@-                        
                                                #@%*##@%##%@@@##*=-.....:==+*#*#+=...:=------=%+. -:--....=+.=+=                       
                                               :%@#*%@%%#%@@@#***+=-:..:---##+=**+:....-=-=-::=*== :*=:=+.  *@%#..                     
                                               .*%#%%###@@@@=***#=+-=-:--:+*%@@@***.....++==++-=-:-. :*+--*:   .+.                     
                                               =@##@*#%@@%*=*%***+=--=---::-@-:---=......+*=-:-:-*#-=..:+.=- @--=.                     
                                                ##@##%@%*=#@%@#++=----:...+*#*=@@#=...... .==::-=:-.#===-..:. .@@#                     
                                                #@**#%#+%%@. +*++*+=--:.-+**+***: .#*......:..:--:.=@@=#%*. :   :                      
                                                =@@@@@%@%#@@@@@==+**=-=+%%::::.:.  .......-#= .:.. @@%+-%#@@@@@@.                      
                                                  @@@@@#%##@%@@=-==*=--:=@@@%%%*###:#**#-+=##.... @@@@@@@*%@@ .                        
                                                    :@@##@*%@@@@---===-:::-*@@*-   . .......... .@@%.:+==.= +                          
                                                  .=.%@#@@#%@%@@@+:-=++===-==-=*#*==.:.......  -@@%*.:@%+#+@@                          
                                                  -#@@@%#%@#%@%%@@@=:-=+====*++::.=+*+:....   @@@##@=*-#-: %@                          
                                              .. .+#@@%@@%%@#@%@%@@@@#==***=-....... ....   @@@+==#@*:#@*.. :#                         
                                         ..:@@@@@@@@%##@*-#@@@%@@@*#@@%#@@@#+=---:.  .... #@@@@@@@%@-#@@@.+.*+=*:                 .    
                                       --+@@@@%#%@%@%%%##@@@@@@@@@@+##==::-#%%#+-.--....=+#@@%*#%@@#@+.:+.  . ....                     
                                     .-#@@@@@@@@@%##%%%%@@#@@@@@%@@%*%#+-:....-**+++*+-:..*%%@@#+%%@@@@@#.=  -+#=...        :.         
                                   .+%%#=:.:-=+*%@@@@@@%%@@%**-@=*%@@**#*++==:..:::..... :@==%##@@++@%%@%+%@@=  .+@%=:=:   -=          
                                  =@@%**@@%*%@+=-%@@@%##@%# @+#%=.+%@@##-.. .:-+**-......#@:-@*-#@#@%%+*=-@@@@@@#*:*@%##%%+            
                               :*@@@=-+%%##@ *@@@@@%@@%#%@-%  % @:..+###*+....=##=..... #@+.#@*:*@@*@@@@# :@@@%*#@@@:@@@@#-@@*         
                             .+%#%#*@@%+-=@@@@*%%%%*@@@@%%*@:@+:=@ ...-=*#- ..+#+:.....:#@:-@-+.*#@@+####%#  -+::#@%=##%==%@@=%+.      
                            :+%#++*###@@@::+@:-==+:=%@@%%@+#*=-**@@=.....-=:..++=..:...#@+.@@%=-%#+@#*%%@#*%*#%==@@=#%%%-#@==%@*++.    
                          ::%@@@%+=+=++*@=@@= =::-.:@@@%@@@@#@.=#%*@# .......:---:..  *@*=#@+@:=%#-***%#%@%@+%@:+@#=%#%**@**@%= =#*    
                         -%%%#+#@@#-+*=:@@=.***++*.-@*-*@@@@=--===@*@@# ..:-::::... :#@*:-@:#@-:%#=#%%%#%#***%@:=@+#%%%%*+@#:%=.+-#.   
                        :+#@@#+++*%++***+@.@%##-+::@@=.:%@@@@@-%:*@* #@@# .::.....=#@@:--%-=@@..@%#%%@@@%++=*#%:=%*####+#@+-@% .%@@    
                      :=##=%@#+=+*+%=+*=.*@@%@%@* +@  .+@#@@@@%@=*%:*:#@@@......=#@%@=:-==:%@@.-%%%%%%%@@=*%#%@-:#####*##==%%#+#@@=    
                     -+%@*:=+**+%@#*=++*-*@@@%@@ :@ -*-@@@%+#@++### #@@@@@@ .:+%%@@*:+=++.*@@%.=@@%%%%%@#:+%%%@+:%@##*##**####%%#:.    
                    :#%*@@*=-+#*+=*%@%=+*%@@@#@* +@ -+.@#%-#=@:#@-*=*@@@#@@++#%%%@@.-=--.=@@@=:*@@%%%%@@#-+*#@@+=@@%#%#**##**##***@-   
                   :+###@@%%#***++===%#.+@@@*@@* @@ @.+@ - +=+..@-+@%##@@@@@@%**:.. .+-:=@@@%-=#@%%%%%%%+-=##%@*=@@%#%#%%#####*=#**:   
                 -#@@***+=++****##%#+=%%#*@@#@@%.+= @ @% .*@ + .*#+=@@=-%%@@@@@@#**@+:-+@@@@=-*%@%%%%%@%+-=%#**#*@%#%%%@@@@%%*+=+##:   
                *%@@@@@#%*+*#==*+=+*=--+@@#+*@@*-@* @+%*= @@.. %#=*=-**@+@%%@@%@%%-==-*@@@@+-+%@%%%%%%@#-=*%%#***%%@@%#*+-==*#%@#*#:   
               ...                      .-.+%*:   -       *                ..+=++*=  -::=-. .:--=-----:.  ::-:::::--::------------::   
                                                                                                                                       
                                                                                                                                       
                                                                                                                                       

```
````
