# Domácí úkoly NI-SCR - Ondřej Černý (cernyo14)

Tento repozitář obsahuje vypracované úkoly ve formátu Jupyter notebooků (`ukol1.ipynb` a `ukol2.ipynb`). Notebooky jsou zde nahrané včetně výstupu buněk, tedy teoreticky nemuselo být nutné ani notebooky spoustět. Pokud bude spustění notebooků nutné, tak je v souboru `requirements.txt` jsou veškeré potřebné Python balíčky ke spuštění.

## Zadání (viz. mail)
### Úkol 1
Vzal byste si nějakou vhodnou časovou řadu a nasadil na ni současně:
- něco z rodiny ARMA (tj. SARIMA, ARIMA apod.) - stačí použít statsmodels a interpretovat
- exp. vyhlazování nebo ETS (což je víceméně totéž, jak zjistíte) - opět statsmodels
- strukturní model s Kalmanovým filtrem - kód na model i filtr je ve cvíkách, stačí nasadit a interpretovat.


### Úkol 2
2. projekt by byl na něco, co vás zaujme a není přímo obsahem předmětu. Nabízí se např.
- detekce outlierů
- porovnání čas. řad, např. pomocí DTW
- nasazení LSTM, nebo Prophetu, nebo Amazon Chronos, nebo jiného nástroje a porovnání např. se SARIMOU
či cokoliv jiného (ale předem mi dejte vědět téma)

Zde jsem si vybral nasazení LSTM

## Obsah repozitáře

- `U2BEDROL5CE_N.csv`: Data o celkové výšce sněhové pokrývky na Bedřichově měřená denně
- `hyperparams.txt` a `hyperparams2.txt`: Soubory obsahující výsledky optimalizace hyperparametrů
- `sarima_output.txt`: Výstup optimalizace modelu SARIMA 
- `tsplot.py`: Python skript pro vykreslování časových řad
- `ukol1.ipynb` a `ukol2.ipynb`: Jupyter notebooky obsahující domácí úkoly
- `weekly_df.csv`: Data z `U2BEDROL5CE_N.csv` předevenná na týdenní průměry
- `requirements.txt`