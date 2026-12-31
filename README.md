## Установка

```
sudo apt install python3-keystone-engine
```

```
git clone https://github.com/GooseGusevich/asm2payload.git
```
## Использование

```
python3 Generate.py <имя> <asm_файл> ['\x00\x0a\x25']
```

### Примеры

```
python3 Generate.py EggHunter egghunter.asm '\x00\x0a\x25'
```
```
python3 Generate.py EggHunter egghunter.asm
```
