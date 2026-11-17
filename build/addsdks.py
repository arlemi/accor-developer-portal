import os,glob
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for g in sorted(glob.glob(ROOT+'/fern/apis/*/generators.yml')):
    slug=os.path.basename(os.path.dirname(g))
    spec=[l for l in open(g) if 'openapi:' in l][0].strip()
    open(g,'w').write(f"""# yaml-language-server: $schema=https://schema.buildwithfern.dev/generators-yml.json
api:
  specs:
    {spec}
groups:
  python-sdk:
    generators:
      - name: fern-python-sdk
        version: 5.42.3
        output:
          location: local-file-system
          path: ../../../sdks/{slug}/python
  typescript-sdk:
    generators:
      - name: fern-typescript
        version: 3.109.2
        output:
          location: local-file-system
          path: ../../../sdks/{slug}/typescript
""")
