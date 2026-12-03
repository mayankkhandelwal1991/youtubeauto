import os
import tempfile

# Everything the tests write goes to a throwaway folder, never the real config/secrets/data.
os.environ['YTAUTO_HOME'] = tempfile.mkdtemp(prefix='ytauto-test-')
