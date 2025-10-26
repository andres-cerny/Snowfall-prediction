# NI-SCR Homework - Ondřej Černý (cernyo14)

This repository contains completed homework assignments in the form of Jupyter notebooks (`ukol1.ipynb` and `ukol2.ipynb`). The notebooks are uploaded with all cell outputs included, so theoretically it is not necessary to run the notebooks. If you do need to run the notebooks, all required Python packages are listed in `requirements.txt`.

## Assignment (see email)
### Task 1
Select a suitable time series and apply simultaneously:
- A model from the ARMA family (e.g., SARIMA, ARIMA, etc.) — use the Statsmodels library and interpret the results
- Exponential smoothing or ETS (which you will find is essentially the same) — also use Statsmodels
- A structural model with a Kalman filter — model code and filter are available from class exercises; just apply and interpret it

### Task 2
The second project involves a topic that interests you and is not directly covered in the course. Possible topics include:
- Outlier detection
- Time series comparison, e.g., using Dynamic Time Warping (DTW)
- Applying LSTM, Prophet, Amazon Chronos, or other tools and comparing results to SARIMA
- Or anything else (please notify me of your chosen topic beforehand)

I chose to apply LSTM.

## Repository Contents

- `U2BEDROL5CE_N.csv`: Daily measurements of total snow depth at Bedřichov
- `hyperparams.txt` and `hyperparams2.txt`: Files containing hyperparameter optimization results
- `sarima_output.txt`: Output of SARIMA model optimization
- `tsplot.py`: Python script for plotting time series
- `ukol1.ipynb` and `ukol2.ipynb`: Jupyter notebooks containing homework assignments
- `weekly_df.csv`: Weekly averaged data derived from `U2BEDROL5CE_N.csv`
- `requirements.txt`: Required Python packages for running the notebooks


--------------CZE---------------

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