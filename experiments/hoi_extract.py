"""Read selected RAR members via libarchive; no extraction to arbitrary paths."""
import ctypes as C
import ctypes.util
from pathlib import Path

def members(path, predicate):
    lib=C.CDLL(ctypes.util.find_library('archive'))
    def bind(name, restype, *args):
        f=getattr(lib,name); f.restype=restype; f.argtypes=list(args);return f
    ptr=C.c_void_p; it=C.c_int; st=C.c_size_t
    new=bind('archive_read_new',ptr); support=bind('archive_read_support_filter_all',it,ptr); fmt=bind('archive_read_support_format_all',it,ptr)
    op=bind('archive_read_open_filename',it,ptr,C.c_char_p,st); nxt=bind('archive_read_next_header',it,ptr,C.POINTER(ptr)); name=bind('archive_entry_pathname',C.c_char_p,ptr)
    read=bind('archive_read_data',C.c_ssize_t,ptr,ptr,st); skip=bind('archive_read_data_skip',it,ptr); free=bind('archive_read_free',it,ptr)
    err=bind('archive_error_string',C.c_char_p,ptr)
    a=new(); e=ptr(); buf=C.create_string_buffer(65536)
    try:
        support(a);fmt(a)
        if op(a,str(Path(path)).encode(),65536)!=0:raise IOError(err(a))
        while True:
            status=nxt(a,C.byref(e))
            if status==1:break
            if status!=0:raise IOError(err(a))
            n=name(e).decode()
            if not predicate(n):
                if skip(a)<0:raise IOError(err(a))
                continue
            blocks=[]
            while True:
                size=read(a,buf,len(buf))
                if size<0:raise IOError(err(a))
                if not size:break
                blocks.append(buf.raw[:size])
            yield n,b''.join(blocks)
    finally:free(a)
