from pathlib import Path
import json
def create():
 a=json.loads(Path('private/audit.json').read_text())
 categories=a['categories']; local=a['local_categories']
 total=a['records'];held=a['local_files'];count=a['highlights'];images=a['previews']
 table='\n'.join('| '+name+' | '+str(categories[name])+' | '+str(local.get(name,0))+' |' for name in sorted(categories))
 text=f"""# Sagrada Família historical archive

Open [the offline viewer](gallery.html) in a browser. The selected sequence contains {count} highlights, and the catalogue includes {images} embedded image previews. The left and right arrow keys move through the highlights or an open record. Escape returns to the list. The viewer uses the network only when you follow a source link.

[Compare the 1933–36 plan with the first aerial view](gallery.html#aerial/1933/1946), then [compare the district in 1975 and 1986](gallery.html#aerial/1975/1986) to locate the new pond and park opposite the Nativity façade. For a guided route through the images, see the [illustrated timeline](gallery.html#timeline) or its [text version](visual-evidence.md).

## Coverage

| Material | Catalogue records | Local files |
| --- | ---: | ---: |
{table}
| Total | {total} | {held} |

A record can describe a scan, a particular illustration in a study, a moving-image source or an item held by an archive. Different records can describe successive reproductions of the same work. Dates can refer to a design, a photograph or its publication. Notes identify these distinctions where known.

* [Index](index.csv) contains dates, titles, authors, source links, rights notes, relative study-file paths and observations. A blank path denotes a linked reference. The viewer’s CSV export omits working paths.
* [Map control points](map-controls.csv) document how the viewer aligns the 1933–36 city plan with later aerial surveys. The fit is approximate, with a typical error of about three metres.
* [File inventory](inventory.csv) distinguishes full-size files from reduced study copies and gives byte sizes, dimensions for stills and SHA-256 hashes for the local research files.
* [Contact sheets](sheets/) use the same identifiers as the catalogue. See each record for the full credits and use terms.
* [Additional links](further-sources.csv) contains {a['further_links']} leads from related Commons categories. They are separate from the {total} main entries and have not been individually checked.

## Rights and access

The viewer and contact sheets reproduce reduced copies of openly licensed or public-domain images. Other records lead to the institution, photographer or distributor. Some collections restrict full-resolution scans or require access to a subscription. The raw study folder includes reference material with separate restrictions. Keep those restrictions with each item. Visibility in an archive alone does not establish a right to include an image or film clip in a production.

The 1933–36 municipal sheet and all twenty orthophotos are from the [Institut Cartogràfic i Geològic de Catalunya](https://www.icgc.cat/en/Geoinformation-and-Maps/Online-services-Geoservices/WMS-Orthoimages/WMS-Territorial-Orthophoto), used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The viewer fits the scanned plan to twenty junctions and shows all views with north at the top. The survey years correspond to the aerial imagery at the centre of the map. Compare features at street level. Roofs and elevated towers can shift between photographs.
"""
 Path('README.md').write_text(text)
if __name__=='__main__':create()
