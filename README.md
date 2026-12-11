# GenTappetiCristian

## Requisiti

- Python 3.10 o successivo installato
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

Installa il package in modalità editable, Pillow e gli strumenti di test con:

```bash
python -m pip install -e ".[test]"
```

## Eseguire i generatori

Con l'ambiente virtuale attivo, avvia uno dei generatori come modulo:

```bash
python -m dal_filo_al_bit.generators.manual
python -m dal_filo_al_bit.generators.configured
python -m dal_filo_al_bit.generators.from_hash
```

Il generatore manuale mantiene anche l'entry point storico `python main.py`; gli altri wrapper compatibili sono `python main_mat.py` e `python rugFromHash.py`. I percorsi predefiniti sono `output/rug1-manual.rug`, `output/out2.png`, `output/out3.png`, `output/palette_codici.png` e `output/testGen.png`. Il lettore `.rug` può essere avviato con `python -m dal_filo_al_bit.rug_file` e salva `output/rug1-manual.png`.

## Struttura

- `src/dal_filo_al_bit/` — package con pattern, applicatore, renderer, parser `.rug` e i tre generatori.
- `tests/` — test dei pattern, dei generatori e del formato seed.
- `assets/references/` — immagini di riferimento del modello.
- `assets/rug_samples/` — campioni `.rug` conservati e catalogati in `README.md`.
- `examples/legacy/tappeto1/` — sorgenti e immagine del sottoprogetto storico.
- `output/` — output generati o storici; non sono esclusi dal controllo versione.

## Test

Esegui la suite con il runner standard della libreria Python:

```bash
python -m unittest discover -s tests
```

È disponibile anche la configurazione pytest nel `pyproject.toml` (`python -m pytest`). I test attuali segnalano tre asserzioni preesistenti in `test_rug_from_hash.py`: `get_n_digit` aggiunge 1 alla cifra decimale estratta. Questo riordino conserva tale comportamento e registra il problema senza modificare o indebolire i test.

## Disattivare l'ambiente virtuale

Quando hai finito, puoi disattivarlo con:

```bash
deactivate
```
