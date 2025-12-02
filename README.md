# Tetris - Modular Python Game

**Autor:** [porucikmajk]
**Jazyk:** Python 3
**Knižnice:** pygame  

---

## Popis hry
Tetris je klasická puzzle hra, kde hráč skladá padajúce bloky rôznych tvarov (tetrominá) tak, aby vytvoril kompletné horizontálne rady.  
- Keď je rada plná, zmizne a hráč získava body.  
- Hra končí, keď sa bloky nahromadia až po horný rad.

---

## Herné funkcie
- Pohyb blokov: šípky ⬅️➡️, dolu pre soft drop, space pre hard drop  
- Rotácia blokov: šípka hore ⬆️  
- Hold: C  
- Pauza: P  
- Zobrazenie: aktuálny kus, ďalšie kusy (next), hold, skóre, level, počet vymazaných radov  
- Zvuky: background hudba, zvuk pri vymazaní riadku  
- Game Over: detekcia konca hry, uloženie highscore  

---

## Požiadavky
- Python 3.11.X 
- pygame  

Inštalácia pygame:

```bash
pip install pygame
