## Install

```
sudo apt install python3-keystone-engine
```

```
git clone https://github.com/GooseGusevich/asm2payload.git
```
## use

```
python3 Generate.py <name> <asm_file> '\x00\x0a\x25'
```

### Example

```
python3 Generate.py EggHunter egghunter.asm '\x00\x0a\x25'
```
```
python3 Generate.py EggHunter egghunter.asm
```
