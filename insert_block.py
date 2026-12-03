import re, sys
def insert_block(path, codefile):
    s = open(path).read()
    code = open(codefile).read().rstrip()
    assert code.startswith('<script>'), 'block must start with <script>'
    m = re.search(r'<script>\n/\* =+\n   KHỞI ĐỘNG', s)
    assert m, 'init anchor not found'
    i = m.start()
    s = s[:i] + code + "\n\n" + s[i:]
    open(path, 'w').write(s)
    print('inserted', codefile)
if __name__ == '__main__':
    insert_block(sys.argv[1], sys.argv[2])
