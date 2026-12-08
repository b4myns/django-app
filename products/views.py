from django.shortcuts import redirect, render

from .models import Commande, Product


def product_list(request):
    products = Product.objects.select_related('category').prefetch_related('ingredients')
    return render(request, 'products/index.html', {'products': products})


def rechercher_produits(request):
    query = request.GET.get('search', '').strip()
    context = {'query': query, 'products': [], 'ingredient_products': [], 'searched': bool(query)}

    if query:
        context['products'] = list(
            Product.objects.filter(prd_name__icontains=query)
            .select_related('category')
            .prefetch_related('ingredients')
        )
        if not context['products']:
            context['ingredient_products'] = list(
                Product.objects.filter(ingredients__ing_name__icontains=query)
                .select_related('category')
                .prefetch_related('ingredients')
                .distinct()
            )

    return render(request, 'products/search.html', context)

from .forms import CommandeForm
def commander_prd(request):
    if request.method == 'POST':
        form = CommandeForm(request.POST)
    if form.is_valid():
        form.save()
        form = CommandeForm()
        mssg='Order submitted. You can enter another one.'
# return redirect("listing") # Redirect to the URL named 'listing'
        return render(request,"commande.html",{"form":form,"message":mssg})
    else:
        form = CommandeForm() # Create an empty form instance
        mssg ='Please fill in all the fields!'
        return render(request,"commande.html",{"form":form,"message":mssg})
def afficher_cmd(request):
        cmds=Commande.objects.all()
        return render(request,"CmdList.html",{"commandes":cmds})
def edit_cmd(request, pk):
    cmd = Commande.objects.get(id=pk) # Retrieve the corresponding order instance
    if request.method=='POST':
             form =CommandeForm(request.POST, instance=cmd)
    # Create an order instance from the submitted data.
    # This instance updates the existing 'cmd' record in the database.
             if form.is_valid():
                form.save()
                return redirect("CmdList") # Redirect to the CmdList URL.
    else:
         form=CommandeForm(instance=cmd) # Display a pre-filled form
    
    return render(request,'CmdEdit.html',{"form":form})