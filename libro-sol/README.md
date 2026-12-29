# El libro del Sol: programas, cuadernos y datos

Material digital de *El libro del Sol. Fundamentos de Astrofísica Solar*, de Santiago Vargas Domínguez.

- `cuadernos/`: seis cuadernos de Jupyter, ya ejecutados, con los ejercicios computacionales de los Apéndices B y C
- `codigo/`: los mismos ejercicios como programas de Python
- `scripts/`: programas con los que se hicieron las figuras. Algunos leen además imágenes que no están en esta carpeta
- `datos/`: datos que leen los programas

## Instalación
Con Python 3.13:

    pip install -r requirements.txt
    cd cuadernos
    jupyter lab

También puede crearse el entorno con `conda env create -f environment.yml`. `requirements-lock.txt` fija todas las dependencias.

## Origen de los datos
SDO/AIA y HMI, GOES-15, RHESSI, e-CALLISTO (Birr) y PSP/FIELDS: archivos de muestra del proyecto SunPy. Modelo solar BS05: J. N. Bahcall y colaboradores. FAL-C: Fontenla y colaboradores. Espectro ASTM G173. Número anual de manchas solares, versión 1: WDC-SILSO, Real Observatorio de Bélgica, Bruselas. `foso_serie.npy`: secuencia de magnetogramas de SDO/HMI de la región NOAA 12470, por medio de Helioviewer.org; `foso_lct.npy`: velocidades calculadas a partir de ella. El catálogo del cuaderno `c1_particiones` es sintético.

## Licencia
Los programas y los cuadernos se distribuyen con la licencia MIT (archivo `LICENSE`). Los datos no están cubiertos por ella y conservan las condiciones de uso de sus fuentes.
