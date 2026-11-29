import collections
import datetime

CAO = 'https://crawl.akrasiac.org/'
CBR2 = 'https://cbro.berotato.org/'
CBRG = 'https://crawl-br.roguelikes.gg/'
CDI = 'https://crawl.dcss.io/crawl/'
CNC = 'https://archive.nemelex.cards/'
CPO = 'https://crawl.project357.org/'
CRG = 'https://crawl.roguelikes.gg/'
CUE = 'https://underhound.eu/crawl/'
CXC = 'https://crawl.xtahua.com/crawl/'
LLD = 'http://lazy-life.ddo.jp/'

USE_TEST = False

TEST_YEAR = USE_TEST and '2026'
TEST_VERSION = USE_TEST and '0.35'
TEST_START_TIME = USE_TEST and (TEST_YEAR + '11302000')
TEST_END_TIME   = USE_TEST and (TEST_YEAR + '12032000')
TEST_CLAN_DEADLINE = (USE_TEST and
                     datetime.datetime(2026, 12, 2, 20))
TEST_HARE_START_TIME = USE_TEST and (TEST_YEAR + '12022000')

# src: str: Name of server this file comes from
# local_path: str: Path this file is stored at
# url: Optional[str]: If set, 'wget -c' the file from this URL
LogSpec = collections.namedtuple('LogSpec', ('src', 'local_path', 'url'))

TEST_LOGS = USE_TEST and [
                 LogSpec('cao', 'logfiles/cao-logfile-0.35', CAO + 'logfile35'),
                 LogSpec('cbr2', 'logfiles/cbr2-logfile-0.35', CBR2 + 'meta/0.35/logfile'),
                 LogSpec('cbrg', 'logfiles/cbrg-logfile-0.35', CBRG + 'meta/0.35/logfile'),
                 LogSpec('cdi', 'logfiles/cdi-logfile-0.35', CDI + 'meta/crawl-0.35/logfile'),
                 LogSpec('cnc', 'logfiles/cnc-logfile-0.35', CNC + 'meta/crawl-0.35/logfile'),
                 LogSpec('cpo', 'logfiles/cpo-logfile-0.35', CPO + 'dcss-logfiles-0.35'),
                 LogSpec('crg', 'logfiles/cbrg-logfile-0.35', CRG + 'meta/0.35/logfile'),
                 LogSpec('cue', 'logfiles/cue-logfile-0.35', CUE + 'meta/0.35/logfile'),
                 LogSpec('cxc', 'logfiles/cxc-logfile-0.35', CXC + 'meta/0.35/logfile'),
                 LogSpec('lld', 'logfiles/lld-logfile-0.35', LLD + 'mirror/meta/0.35/logfile'),
  ]

TEST_MILESTONES = USE_TEST and [
                 LogSpec('cao', 'milestones/cao-milestones-0.35', CAO + 'milestones35'),
                 LogSpec('cbr2', 'milestones/cbr2-milestones-0.35', CBR2 + 'meta/0.35/milestones'),
                 LogSpec('cbrg', 'milestones/cbrg-milestones-0.35', CBRG + 'meta/0.35/milestones'),
                 LogSpec('cdi', 'milestones/cdi-logfile-0.35', CDI + 'meta/crawl-0.35/milestones'),
                 LogSpec('cnc', 'milestones/cnc-milestones-0.35', CNC + 'meta/crawl-0.35/milestones'),
                 LogSpec('cpo', 'milestones/cpo-milestones-0.35', CPO + 'dcss-milestones-0.35'),
                 LogSpec('crg', 'milestones/crg-milestones-0.35', CRG + 'meta/0.35/milestones'),
                 LogSpec('cue', 'milestones/cue-milestones-0.35', CUE + 'meta/0.35/milestones'),
                 LogSpec('cxc', 'milestones/cxc-milestones-0.35', CXC + 'meta/0.35/milestones'),
                 LogSpec('lld', 'milestones/lld-milestones-0.35', LLD + 'mirror/meta/0.35/milestones'),
  ]
