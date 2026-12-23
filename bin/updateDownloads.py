#!/usr/bin/python3
# Based on https://github.com/asstermo/asstermo.github.io/blob/master/bin/updateDownloads.py
# Moded with assistance from Office 365 Copilot

import urllib.request
import json
import dateutil.parser

websites = [
    'https://api.github.com/repos/blueCFD/Core/releases',
]

print('File name <br/> File last updated (Y-M-D) | # Accesses')
print('---: | :---:')

for website in websites:

    with urllib.request.urlopen(website) as response:
        data = json.load(response)

    for releaseItem in data:

        for asset in releaseItem['assets']:
            assetDT = dateutil.parser.parse(asset['updated_at'])

            print(
                '[%s](%s) <br/> %s | %d' %
                (
                    asset['name'],
                    asset['browser_download_url'],
                    assetDT.strftime('%Y-%m-%d'),
                    asset['download_count']
                )
            )
