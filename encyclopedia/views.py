from django.shortcuts import render, redirect
from django import forms
from django.http import HttpResponseRedirect
import random
from markdown2 import markdown

from . import util


class NewPageForm(forms.Form):
    title = forms.CharField(label="Title")


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })


def entry(request, title):    
    content = util.get_entry(title)

    if content is None:
        results = [entry for entry in util.list_entries() if title.lower() in entry.lower()]

        if not results:
            return render(request, "encyclopedia/entry.html", {
                "title": "Error",
                "content": f"No matches found for '{title}'."
            })
        else:
            return render(request, "encyclopedia/search_results.html", {
                "query": title,
                "results": results
            })
    else:
        return render(request, "encyclopedia/entry.html", {
            "title": title,
            "content": markdown(content)
        })
    

def search(request):
    if request.method == "POST":
        return redirect("entry", title=request.POST.get("q", "").strip())
    

def newpage(request):
    if request.method == "POST":
        form = NewPageForm(request.POST)

        if form.is_valid():
            title = form.cleaned_data["title"]
            entries = [entry.lower() for entry in util.list_entries()]

            if title.lower() in entries:
                return render(request, "encyclopedia/entry.html", {
                    "title": "Error",
                    "content": f"The page ({title}) you are trying to save already exists."
                })
            else:
                content = request.POST.get("content", "")
                util.save_entry(title, "# " + title + "\n" * 2 + content)

                return redirect("entry", title=title)

    return render(request, "encyclopedia/newpage.html", {
        "form": NewPageForm()
    })


def edit_page(request, title):
    if request.method == "POST":
        content = request.POST.get("content", "")
        util.save_entry(title, content)

        return redirect("entry", title=title)
    else:
        content = util.get_entry(title)

        return render(request, "encyclopedia/edit_page.html", {
            "title": title,
            "content": content
        })
    

def random_page(request):
    title = random.choice(util.list_entries())
    
    return redirect("entry", title=title)