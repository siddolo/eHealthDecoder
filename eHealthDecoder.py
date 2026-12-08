'''
eHealth EU Digital Green Certificate Decoder

Pasquale 'sid' Fiorillo
https://github.com/siddolo/eHealthDecoder
'''

import sys
import zlib
import cbor2
import json
from base45 import b45decode, b45encode
from cose.messages import Enc0Message, CoseMessage

if len(sys.argv) != 2:
    sys.exit('Usage: eHealthDecoder.py <QR CODE DATA>\nPass exactly one argument: the full payload printed by the QR code, e.g. "HC1:...".')
QrCodeData = sys.argv[1]
HealthCertificateVersion = QrCodeData[2]
Base45EncodedData = QrCodeData[4:]
ZlibCompressedData = b45decode(Base45EncodedData)
COSESignedDocument = zlib.decompress(ZlibCompressedData)
CBORBinaryDocument = CoseMessage.decode(COSESignedDocument)
JSONDocument = cbor2.loads(CBORBinaryDocument.payload)
print(f'Health Certificate Version: {HealthCertificateVersion}')
print(json.dumps(JSONDocument, indent=4))

