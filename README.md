# GenTappetiCristian

## Requisiti

- Python 3 installato
- Git installato

## Clonare il repository

Apri il terminale ed esegui:

```bash
git clone https://github.com/DalFiloAlBit/GenTappetiCristian.git
cd GenTappetiCristian
```

## Creare e attivare un ambiente virtuale

### Windows (PowerShell)

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

Se usi il Prompt dei comandi di Windows, attiva l'ambiente con:

```cmd
venv\Scripts\activate.bat
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Quando l'ambiente virtuale è attivo, il suo nome (`venv`) compare nel prompt del terminale.

## Installare le dipendenze

Se nel repository è presente `requirements.txt`, installa le dipendenze con:

```bash
pip install -r requirements.txt
```

## Eseguire il programma

Con l'ambiente virtuale attivo, avvia `main.py`:

```bash
python main.py
```

Su Linux/macOS, se `python` non è disponibile, usa:

```bash
python3 main.py
```

## Disattivare l'ambiente virtuale

Quando hai finito, puoi disattivarlo con:

```bash
deactivate
```
