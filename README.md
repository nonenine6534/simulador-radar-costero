# Simulador de radar costero

Vigila una zona costera simulada y clasifica contactos por urgencia.

## Problema que resuelve
En una pantalla de radar no todos los contactos importan igual. Este programa calcula la distancia en millas náuticas desde la estación, marca los que están dentro de la zona restringida, los rápidos (20 nudos o más) y los fuera de alcance, y ordena la lista poniendo primero lo que exige atención.

## Cómo ejecutar
```bash
python3 main.py
python3 test_main.py
```

## Ejemplo
Un pesquero a 2,24 mn sale como `zona_restringida` y encabeza la lista; una lancha a 28 nudos sale `rapido`; un contacto a más de 24 mn queda `fuera_de_alcance`.

Proyecto educativo de Carlos Destrades (nonenine6534), serie de barcos y radares. Datos simulados.
