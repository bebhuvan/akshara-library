# Akshara Public-Domain Digital Library (`akshara-library`)

**96 full scholarly editions · 1561 structured CSV/JSON statistical tables · CC BY 4.0**

Every edition in this repository is compiled from camera-original Archive.org JP2 scans with 100% diplomatic orthographic fidelity.

## Per-Book Folder Structure

```text
collections/<collection>/<book_id>/
  README.md              # Overview, proofing link & direct release links
  audit/                 # Raw proofreading & audit trail (dossier, corrections, scan_checks, proof_ledger)
  EDITORIAL_NOTE.md      # Source scan SHA-256 & normalization policy
  EDITION_REPORT.md      # 100-point rubric breakdown & validator telemetry
  PROOFING_BRIEFING.md   # Open items for community proofreaders
  edition_manifest.json  # Machine metadata & provenance tags
  cover.svg / cover.webp # Contextual series cover
  html/<book_id>.html    # Single-page Gutenberg-style HTML
  markdown/<book_id>.md  # Scholarly Markdown
  tei/<book_id>.tei.xml  # TEI P5 XML archival master
  figures/*.webp         # Cropped plates & maps
  datasets/              # Diplomatic 2D + Tidy CSV/JSON tables
```

Typeset EPUB 3 (`<book_id>.epub`), Print PDF (`<book_id>.pdf`), and de-blotted `.originals.pdf` camera scan backups live under GitHub Releases (`edition-<book_id>`).

## Complete Catalog

| Title | Author(s) | Year | Tier | Rubric | Tables |
| :--- | :--- | :---: | :--- | ---: | ---: |
| [A Brief History of the Indian Peoples](collections/general-heritage/brief-history-indian-peoples/README.md) | Sir William Wilson Hunter | 1907 | `machine_checked` | 100.0 | 3 |
| [A Comprehensive History of India, Vol. I](collections/general-heritage/comprehensive-history-india-v1/README.md) | Henry Beveridge | 1862 | `machine_checked` | 100.0 | 2 |
| [A Comprehensive History of India, Vol. II](collections/general-heritage/comprehensive-history-india-v2/README.md) | Henry Beveridge | 1862 | `machine_checked` | 100.0 | 0 |
| [A Guide to the India Office Records, 1600–1858](collections/indian-economic-history/guide-to-india-office-records-1919/README.md) | William Foster | 1919 | `machine_checked` | 100.0 | 14 |
| [A History of the Sikhs, from the Origin of the Nation to the Battles of the Sutlej](collections/general-heritage/history-of-the-sikhs-cunningham-1853/README.md) | Joseph Davey Cunningham | 1853 | `machine_checked` | 100.0 | 11 |
| [A Journey from Madras through the Countries of Mysore, Canara, and Malabar](collections/indian-economic-history/journey-from-madras-vol-i/README.md) | Francis Buchanan | 1807 | `community` | 81.8 | 43 |
| [A Journey from Madras through the Countries of Mysore, Canara, and Malabar](collections/indian-economic-history/journey-from-madras-vol-ii/README.md) | Francis Buchanan | 1807 | `community` | 75.6 | 64 |
| [A Journey from Madras through the Countries of Mysore, Canara, and Malabar](collections/indian-economic-history/journey-from-madras-vol-iii/README.md) | Francis Buchanan | 1807 | `community` | 78.0 | 70 |
| [An Essay on the Economic Causes of Famines in India](collections/indian-economic-history/economic-causes-of-famines-in-india-ray-1909/README.md) | Satis Chandra Ray | 1909 | `community` | 99.8 | 4 |
| [Ancient India](collections/general-heritage/ancient-india-aiyangar-1911/README.md) | S. Krishnaswami Aiyangar | 1911 | `community` | 99.8 | 1 |
| [Early History of Vaishnavism in South India](collections/general-heritage/early-history-vaishnavism-south-india-aiyangar-1920/README.md) | S. Krishnaswami Aiyangar | 1920 | `community` | 97.4 | 2 |
| [Early Travels in India, 1583–1619](collections/indian-economic-history/early-travels-in-india-1583-1619/README.md) | William Foster | 1921 | `community` | 100.0 | 0 |
| [East India (Exchange and Currency): Announcements Concerning the Recommendations of the Committee on Indian Exchange and Currency (Cmd. 626)](collections/indian-economic-history/east-india-exchange-currency-1920/README.md) | Great Britain. India Office | 1920 | `machine_checked` | 100.0 | 0 |
| [Economics in India](collections/indian-economic-history/economics-in-india-inaugural-lecture-jevons-1915/README.md) | H. Stanley Jevons | 1915 | `machine_checked` | 100.0 | 0 |
| [England's Debt to India](collections/indian-economic-history/englands-debt-to-india-lajpat-rai-1917/README.md) | Lala Lajpat Rai | 1917 | `community` | 99.0 | 73 |
| [Essays, Speeches, Addresses and Writings (on Indian Politics) of the Hon'ble Dadabhai Naoroji](collections/indian-economic-history/essays-speeches-addresses-writings-naoroji-1887/README.md) | Dadabhai Naoroji, Chunilal Lallubhai Parekh | 1887 | `community` | 79.7 | 150 |
| [Exposition of the Practical Operation of the Judicial and Revenue Systems of India](collections/indian-economic-history/judicial-revenue-systems-india-rammohun-1832/README.md) | Rammohun Roy | 1832 | `machine_checked` | 100.0 | 3 |
| [Famines and Land Assessments in India](collections/indian-economic-history/famines-and-land-assessments/README.md) | Romesh Chunder Dutt | 1900 | `community` | 87.9 | 27 |
| [From Akbar to Aurangzeb](collections/indian-economic-history/from-akbar-to-aurangzeb/README.md) | W. H. Moreland | 1923 | `community` | 96.0 | 27 |
| [Gokhale and Economic Reforms](collections/indian-economic-history/gokhale-and-economic-reforms-kale-1916/README.md) | Vaman Govind Kale | 1916 | `community` | 99.2 | 13 |
| [Govinda Sámanta, or The History of a Bengal Ráiyat](collections/general-heritage/govinda-samanta-lal-behari-day-1874/README.md) | Rev. Lál Behári Day | 1874 | `community` | 99.8 | 0 |
| [India and the Tariff Problem](collections/indian-economic-history/india-and-the-tariff-problem-lees-smith-1909/README.md) | H. B. Lees-Smith | 1909 | `machine_checked` | 100.0 | 5 |
| [India at the Death of Akbar](collections/indian-economic-history/india-at-the-death-of-akbar/README.md) | W. H. Moreland | 1920 | `machine_checked` | 100.0 | 5 |
| [India: What Can It Teach Us?](collections/general-heritage/india-what-can-it-teach-us/README.md) | F. Max Müller | 1892 | `machine_checked` | 100.0 | 2 |
| [Indian Famines, Their Causes and Prevention](collections/indian-economic-history/indian-famines-causes-prevention-dutt-1901/README.md) | Romesh Chunder Dutt | 1901 | `community` | 95.0 | 3 |
| [Indian Finance](collections/indian-economic-history/indian-finance-moxon-1881/README.md) | Thomas Bouchier Moxon | 1881 | `machine_checked` | 100.0 | 9 |
| [Indian Shipping](collections/indian-economic-history/indian-shipping/README.md) | Radhakumud Mookerji | 1912 | `machine_checked` | 100.0 | 7 |
| [Introduction to the Peishwa's Diaries](collections/indian-economic-history/peishwas-diaries-intro/README.md) | Mahadev Govind Ranade | 1900 | `machine_checked` | 100.0 | 0 |
| [Land and Labour in a Deccan Village](collections/indian-economic-history/land-and-labour-deccan-village-study-1/README.md) | Harold H. Mann, D. L. Sahasrabuddhe, N. V. Kanitkar, V. A. Tamhane | 1917 | `community` | 97.3 | 119 |
| [Lays of Ancient India](collections/general-heritage/lays-of-ancient-india/README.md) | Romesh Chunder Dutt | 1894 | `machine_checked` | 100.0 | 1 |
| [Letters from Malabar](collections/general-heritage/letters-from-malabar/README.md) | Jacob Canter Visscher | 1862 | `machine_checked` | 100.0 | 5 |
| [Life and Letters of Toru Dutt](collections/general-heritage/life-and-letters-of-toru-dutt/README.md) | Harihar Das | 1921 | `machine_checked` | 100.0 | 0 |
| [Life in an Indian Village](collections/general-heritage/life-in-an-indian-village/README.md) | T. Ramakrishna | 1891 | `machine_checked` | 100.0 | 0 |
| [Modern Religious Movements in India](collections/general-heritage/modern-religious-movements-india/README.md) | John Nicol Farquhar | 1915 | `machine_checked` | 100.0 | 5 |
| [Musalmans and Money-Lenders in the Punjab](collections/indian-economic-history/musalmans-and-money-lenders/README.md) | Septimus Smet Thorburn | 1886 | `community` | 96.4 | 13 |
| [Poverty and Un-British Rule in India](collections/indian-economic-history/poverty-and-un-british-rule/README.md) | Dadabhai Naoroji | 1901 | `community` | 71.6 | 169 |
| [Recent Economic Developments in the Punjab](collections/indian-economic-history/recent-economic-developments-punjab-wilson-1910/README.md) | James Wilson | 1910 | `machine_checked` | 100.0 | 15 |
| [Reconstructing India](collections/indian-economic-history/reconstructing-india-visvesvaraya-1920/README.md) | M. Visvesvaraya | 1920 | `machine_checked` | 100.0 | 8 |
| [Remarks on the Husbandry and Internal Commerce of Bengal](collections/indian-economic-history/remarks-husbandry-commerce-bengal-1804/README.md) | Henry Thomas Colebrooke | 1804 | `machine_checked` | 100.0 | 17 |
| [Report on Past Famines in the Bombay Presidency](collections/indian-economic-history/report-past-famines-bombay-etheridge-1868/README.md) | A. T. Etheridge | 1868 | `community` | 88.5 | 62 |
| [Romantic Tales from the Panjab, with Indian Nights' Entertainment](collections/general-heritage/romantic-tales-panjab-swynnerton-1908/README.md) | Charles Swynnerton | 1908 | `community` | 97.0 | 0 |
| [Some Aspects of Indian Commerce and Industry](collections/indian-economic-history/some-aspects-indian-commerce-industry-shirras-1911/README.md) | G. Findlay Shirras | 1911 | `machine_checked` | 100.0 | 2 |
| [Some Contributions of South India to Indian Culture](collections/general-heritage/contributions-south-india-indian-culture-aiyangar-1923/README.md) | S. Krishnaswami Aiyangar | 1923 | `community` | 99.0 | 1 |
| [Sources of Vijayanagar History](collections/general-heritage/sources-vijayanagar-history-aiyangar-1919/README.md) | S. Krishnaswami Aiyangar | 1919 | `community` | 97.2 | 1 |
| [South India and Her Muhammadan Invaders](collections/general-heritage/south-india-muhammadan-invaders-aiyangar-1921/README.md) | S. Krishnaswami Aiyangar | 1921 | `community` | 99.8 | 1 |
| [Speeches and Writings of Dadabhai Naoroji](collections/indian-economic-history/speeches-and-writings-naoroji-1918/README.md) | Dadabhai Naoroji | 1918 | `community` | 92.4 | 39 |
| [Speeches and Writings of Sarojini Naidu](collections/general-heritage/speeches-writings-sarojini-naidu/README.md) | Sarojini Naidu | 1925 | `machine_checked` | 100.0 | 0 |
| [The Beginnings of South Indian History](collections/general-heritage/beginnings-south-indian-history-aiyangar-1918/README.md) | S. Krishnaswami Aiyangar | 1918 | `machine_checked` | 100.0 | 2 |
| [The Commentary of Father Monserrate, S.J., on his Journey to the Court of Akbar](collections/general-heritage/commentary-of-father-monserrate-1922/README.md) | Antonio Monserrate, John S. Hoyland, S. N. Banerjee | 1922 | `machine_checked` | 100.0 | 1 |
| [The Early History of India](collections/general-heritage/early-history-of-india-1924/README.md) | Vincent A. Smith | 1924 | `community` | 86.3 | 15 |
| [The Early History of the Tea Industry in North-East India](collections/indian-economic-history/early-history-tea-industry/README.md) | Harold H. Mann | 1918 | `community` | 97.0 | 3 |
| [The East India Trade in the XVIIth Century, in Its Political and Economic Aspects](collections/indian-economic-history/east-india-trade-17th-century-khan/README.md) | Shafaat Ahmad Khan | 1923 | `community` | 92.0 | 13 |
| [The Economic History of India in the Victorian Age](collections/indian-economic-history/economic-history-india-victorian-age-dutt/README.md) | Romesh Chunder Dutt | 1904 | `community` | 98.5 | 74 |
| [The Economic History of India Under Early British Rule](collections/indian-economic-history/economic-history-india-early-british-dutt/README.md) | Romesh Chunder Dutt | 1906 | `community` | 96.0 | 27 |
| [The Economic Life of a Bengal District](collections/indian-economic-history/economic-life-bengal-district-faridpur-1916/README.md) | J. C. Jack | 1916 | `machine_checked` | 100.0 | 20 |
| [The Economic Transition in India](collections/indian-economic-history/economic-transition-in-india-morison-1911/README.md) | Theodore Morison | 1911 | `community` | 99.8 | 17 |
| [The English Factories in India, 1618–1621](collections/indian-economic-history/english-factories-india-1618-1621-vol-01/README.md) | William Foster | 1906 | `machine_checked` | 100.0 | 5 |
| [The English Factories in India, 1622–1623](collections/indian-economic-history/english-factories-india-1622-1623-vol-02/README.md) | William Foster | 1908 | `machine_checked` | 100.0 | 0 |
| [The English Factories in India, 1624–1629](collections/indian-economic-history/english-factories-india-1624-1629-vol-03/README.md) | William Foster | 1909 | `community` | 100.0 | 1 |
| [The English Factories in India, 1630–1633](collections/indian-economic-history/english-factories-india-1630-1633-vol-04/README.md) | William Foster | 1910 | `machine_checked` | 100.0 | 1 |
| [The English Factories in India, 1634–1636](collections/indian-economic-history/english-factories-india-1634-1636-vol-05/README.md) | William Foster | 1911 | `machine_checked` | 100.0 | 0 |
| [The English Factories in India, 1637–1641](collections/indian-economic-history/english-factories-india-1637-1641-vol-06/README.md) | William Foster | 1912 | `community` | 100.0 | 0 |
| [The English Factories in India, 1642–1645](collections/indian-economic-history/english-factories-india-1642-1645-vol-07/README.md) | William Foster | 1913 | `machine_checked` | 100.0 | 1 |
| [The English Factories in India, 1646–1650](collections/indian-economic-history/english-factories-india-1646-1650-vol-08/README.md) | William Foster | 1914 | `machine_checked` | 100.0 | 0 |
| [The English Factories in India, 1651–1654](collections/indian-economic-history/english-factories-india-1651-1654-vol-09/README.md) | William Foster | 1915 | `machine_checked` | 100.0 | 0 |
| [The English Factories in India, 1655–1660](collections/indian-economic-history/english-factories-india-1655-1660-vol-10/README.md) | William Foster | 1921 | `community` | 100.0 | 0 |
| [The English Factories in India, 1661–1664](collections/indian-economic-history/english-factories-india-1661-1664-vol-11/README.md) | William Foster | 1923 | `community` | 97.0 | 0 |
| [The English Factories in India, 1665–1667](collections/indian-economic-history/english-factories-india-1665-1667-vol-12/README.md) | Sir William Foster | 1925 | `community` | 100.0 | 2 |
| [The History & Economics of Indian Famines](collections/indian-economic-history/history-and-economics-indian-famines-loveday-1914/README.md) | Alexander Loveday | 1914 | `machine_checked` | 100.0 | 9 |
| [The History of British India](collections/general-heritage/history-of-british-india-mill-vol-1/README.md) | James Mill, Horace Hayman Wilson | 1840 | `machine_checked` | 100.0 | 1 |
| [The Imperial Gazetteer of India: The Indian Empire, Vol. I — Descriptive](collections/indian-economic-history/imperial-gazetteer-of-india-vol-01-descriptive/README.md) | Great Britain. India Office | 1907 | `community` | 89.0 | 81 |
| [The Imperial Gazetteer of India: The Indian Empire, Vol. II — Historical](collections/indian-economic-history/imperial-gazetteer-of-india-vol-02-historical/README.md) | Great Britain. India Office | 1908 | `community` | 99.8 | 0 |
| [The Imperial Gazetteer of India: The Indian Empire, Vol. III — Economic](collections/indian-economic-history/imperial-gazetteer-of-india-vol-03-economic/README.md) | Great Britain. India Office | 1907 | `community` | 96.0 | 96 |
| [The Imperial Gazetteer of India: The Indian Empire, Vol. IV — Administrative](collections/indian-economic-history/imperial-gazetteer-of-india-vol-04-administrative/README.md) | Great Britain. India Office | 1907 | `machine_checked` | 100.0 | 60 |
| [The Indian Craftsman](collections/general-heritage/the-indian-craftsman/README.md) | Ananda K. Coomaraswamy | 1909 | `machine_checked` | 100.0 | 0 |
| [The Mughal Administration: Six Lectures](collections/general-heritage/mughal-administration/README.md) | Jadunath Sarkar | 1920 | `machine_checked` | 100.0 | 0 |
| [The People of India](collections/general-heritage/people-of-india/README.md) | Sir Herbert Hope Risley | 1915 | `machine_checked` | 100.0 | 44 |
| [The Periplus of the Erythræan Sea: Travel and Trade in the Indian Ocean by a Merchant of the First Century](collections/indian-economic-history/periplus-erythraean-sea/README.md) | Wilfred H. Schoff | 1912 | `machine_checked` | 100.0 | 4 |
| [The Private Diary of Ananda Ranga Pillai, Vol. I](collections/general-heritage/private-diary-ananda-ranga-pillai-vol-1/README.md) | Ananda Ranga Pillai, J. Frederick Price, K. Rangachari | 1904 | `community` | 95.0 | 12 |
| [The Private Diary of Ananda Ranga Pillai, Vol. II](collections/general-heritage/private-diary-ananda-ranga-pillai-vol-2/README.md) | Ananda Ranga Pillai, J. Frederick Price, K. Rangachari | 1907 | `community` | 95.0 | 1 |
| [The Private Diary of Ananda Ranga Pillai, Vol. III](collections/general-heritage/private-diary-ananda-ranga-pillai-vol-3/README.md) | Ananda Ranga Pillai, J. Frederick Price, K. Rangachari | 1914 | `community` | 95.0 | 5 |
| [The Private Diary of Ananda Ranga Pillai, Vol. IV](collections/general-heritage/private-diary-ananda-ranga-pillai-vol-4/README.md) | Ananda Ranga Pillai, H. Dodwell | 1916 | `community` | 90.0 | 9 |
| [The Private Diary of Ananda Ranga Pillai, Vol. IX](collections/general-heritage/private-diary-ananda-ranga-pillai-vol-9/README.md) | Ananda Ranga Pillai, H. Dodwell | 1924 | `community` | 95.0 | 4 |
| [The Private Diary of Ananda Ranga Pillai, Vol. V](collections/general-heritage/private-diary-ananda-ranga-pillai-vol-5/README.md) | Ananda Ranga Pillai, H. Dodwell | 1917 | `community` | 95.0 | 0 |
| [The Private Diary of Ananda Ranga Pillai, Vol. VI](collections/general-heritage/private-diary-ananda-ranga-pillai-vol-6/README.md) | Ananda Ranga Pillai, H. Dodwell | 1918 | `community` | 95.0 | 4 |
| [The Private Diary of Ananda Ranga Pillai, Vol. VII](collections/general-heritage/private-diary-ananda-ranga-pillai-vol-7/README.md) | Ananda Ranga Pillai, H. Dodwell | 1919 | `community` | 92.0 | 8 |
| [The Private Diary of Ananda Ranga Pillai, Vol. VIII](collections/general-heritage/private-diary-ananda-ranga-pillai-vol-8/README.md) | Ananda Ranga Pillai, H. Dodwell | 1922 | `community` | 95.0 | 3 |
| [The Private Diary of Ananda Ranga Pillai, Vol. X](collections/general-heritage/private-diary-ananda-ranga-pillai-vol-10/README.md) | Ananda Ranga Pillai, H. Dodwell | 1925 | `community` | 95.0 | 3 |
| [The Private Diary of Ananda Ranga Pillai, Vol. XI](collections/general-heritage/private-diary-ananda-ranga-pillai-vol-11/README.md) | Ananda Ranga Pillai, H. Dodwell | 1927 | `community` | 92.0 | 3 |
| [The Private Diary of Ananda Ranga Pillai, Vol. XII](collections/general-heritage/private-diary-ananda-ranga-pillai-vol-12/README.md) | Ananda Ranga Pillai, H. Dodwell | 1928 | `community` | 95.0 | 1 |
| [The Pālas of Bengal](collections/general-heritage/palas-of-bengal/README.md) | R. D. Banerji | 1915 | `community` | 86.4 | 0 |
| [The Register of Letters &c. of the Governour and Company of Merchants of London Trading into the East Indies, 1600–1619](collections/indian-economic-history/eic-first-letter-book-1600-1619/README.md) | George Birdwood, William Foster | 1893 | `community` | 99.8 | 18 |
| [The Religion of the Veda](collections/general-heritage/religion-of-the-veda/README.md) | Maurice Bloomfield | 1908 | `machine_checked` | 100.0 | 0 |
| [The Rig-Veda and Vedic Religion](collections/general-heritage/rig-veda-vedic-religion/README.md) | A. C. Clayton | 1913 | `machine_checked` | 100.0 | 3 |
| [The Truth About Indian Opium](collections/indian-economic-history/truth-about-indian-opium/README.md) | G. Graham Dixon, Great Britain. India Office | 1922 | `machine_checked` | 100.0 | 13 |
| [While Sewing Sandals](collections/general-heritage/while-sewing-sandals/README.md) | Emma Rauschenbusch-Clough | 1899 | `machine_checked` | 100.0 | 1 |
