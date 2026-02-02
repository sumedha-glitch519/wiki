from django.shortcuts import render

from . import util


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def ent(request,name):
    x=util.get_entry(name)
    return render(request,"encyclopedia/entry.html",{
        "entry":x,"title":name
    })