from pathlib import Path
base=Path('/opt/nvm/versions/node/v22.16.0/lib/node_modules/npm/node_modules/qrcode-terminal/vendor/QRCode')
files=['QRMode','QRMath','QRErrorCorrectLevel','QRMaskPattern','QR8bitByte','QRBitBuffer','QRPolynomial','QRRSBlock','QRUtil','index']
parts=['(function(){const M={};']
for name in files:
    src=(base/(name+'.js')).read_text()
    parts.append(f"M['{name}']={{exports:{{}}}};(function(require,module,exports){{\n{src}\n}})(function(p){{const n=p.replace('./','').replace('.js','');return M[n].exports;}},M['{name}'],M['{name}'].exports);")
parts.append("window.QRCodeCore=M['index'].exports;})();")
Path('/mnt/data/baba_work/qrcode-core.js').write_text('\n'.join(parts))
