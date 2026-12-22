import openpyxl,csv,glob,os
from collections import Counter,defaultdict
S="."
def tsvs():
    d=[]
    for f in sorted(glob.glob("0*.tsv")):
        for r in csv.DictReader(open(f,newline='',encoding='utf-8'),delimiter='\t'): r['_f']=f; d.append(r)
    return d
def xl(f):
    wb=openpyxl.load_workbook(f,data_only=True); d=[]
    for ws in wb.worksheets[:6]:
        rows=list(ws.iter_rows(values_only=True)); h=rows[0]
        for i,r in enumerate(rows[1:],2):
            x={k:('' if v is None else str(v)) for k,v in zip(h,r)}; x['_sheet']=ws.title; x['_row']=i; d.append(x)
    return d
def fasta(f):
    d={};k=None
    for l in open(f):
        if l[0]=='>': k=l[1:].strip(); d[k]=''
        else: d[k]+=l.strip()
    return d
