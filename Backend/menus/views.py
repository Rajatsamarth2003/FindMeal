
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied

from restaurants.models import Restaurant
from .models import Category, MenuItem
from .forms import CategoryForm, MenuItemForm


# ==========================================
# RESTAURANT ADMIN CATEGORY LIST
# ==========================================

@login_required
def category_list(request):

    if request.user.role != 'RESTAURANT_ADMIN':
        return redirect('user_login')

    restaurant = get_object_or_404(
        Restaurant,
        owner=request.user
    )

    categories = Category.objects.filter(
        restaurant=restaurant
    ).order_by('category_name')

    return render(
        request,
        'menus/category_list.html',
        {
            'categories': categories,
            'restaurant': restaurant
        }
    )


# ==========================================
# ADD CATEGORY
# ==========================================

@login_required
def category_add(request):

    if request.user.role != 'RESTAURANT_ADMIN':
        return redirect('user_login')

    restaurant = get_object_or_404(
        Restaurant,
        owner=request.user
    )

    if request.method == 'POST':

        form = CategoryForm(request.POST)

        if form.is_valid():

            category = form.save(commit=False)
            category.restaurant = restaurant
            category.save()

            messages.success(
                request,
                'Category added successfully!'
            )

            return redirect('category_list')

    else:
        form = CategoryForm()

    return render(
        request,
        'menus/category_form.html',
        {'form': form, 'title': 'Add Category'}
    )


# ==========================================
# EDIT CATEGORY
# ==========================================

@login_required
def category_edit(request, pk):

    if request.user.role != 'RESTAURANT_ADMIN':
        return redirect('user_login')

    restaurant = get_object_or_404(
        Restaurant,
        owner=request.user
    )

    category = get_object_or_404(
        Category,
        pk=pk,
        restaurant=restaurant
    )

    if request.method == 'POST':

        form = CategoryForm(
            request.POST,
            instance=category
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Category updated successfully!'
            )

            return redirect('category_list')

    else:
        form = CategoryForm(instance=category)

    return render(
        request,
        'menus/category_form.html',
        {'form': form, 'title': 'Edit Category'}
    )


# ==========================================
# DELETE CATEGORY
# ==========================================

@login_required
def category_delete(request, pk):

    if request.user.role != 'RESTAURANT_ADMIN':
        return redirect('user_login')

    restaurant = get_object_or_404(
        Restaurant,
        owner=request.user
    )

    category = get_object_or_404(
        Category,
        pk=pk,
        restaurant=restaurant
    )

    if request.method == 'POST':

        category.delete()

        messages.success(
            request,
            'Category deleted successfully!'
        )

    return redirect('category_list')


# ==========================================
# RESTAURANT ADMIN MENU ITEM LIST
# ==========================================


@login_required
def menu_item_list(request):

    # Only restaurant admin can access this page
    if request.user.role != 'RESTAURANT_ADMIN':
        raise PermissionDenied("You are not authorized to access this page.")

    # Get restaurant owned by logged-in admin
    restaurant = get_object_or_404(
        Restaurant,
        owner=request.user
    )

    # Get only this restaurant's menu items
    menu_items = MenuItem.objects.filter(
        category__restaurant=restaurant
    ).select_related('category').order_by('food_name')

    return render(
        request,
        'menus/menu_item_list.html',
        {
            'menu_items': menu_items,
            'restaurant': restaurant
        }
    )


# ==========================================
# ADD MENU ITEM
# ==========================================

@login_required
def menu_item_add(request):

    if request.user.role != 'RESTAURANT_ADMIN':
        return redirect('user_login')

    restaurant = get_object_or_404(
        Restaurant,
        owner=request.user
    )

    if request.method == 'POST':

        form = MenuItemForm(
            request.POST,
            request.FILES
        )

        form.fields['category'].queryset = Category.objects.filter(
            restaurant=restaurant
        )

        if form.is_valid():

            menu_item = form.save()

            messages.success(
                request,
                'Food item added successfully!'
            )

            return redirect('menu_item_list')

    else:

        form = MenuItemForm()

        form.fields['category'].queryset = Category.objects.filter(
            restaurant=restaurant
        )

    return render(
        request,
        'menus/menu_item_form.html',
        {
            'form': form,
            'title': 'Add Food Item'
        }
    )


# ==========================================
# EDIT MENU ITEM
# ==========================================


@login_required
def menu_item_edit(request, pk):

    if request.user.role != 'RESTAURANT_ADMIN':
        raise PermissionDenied(
            "You are not authorized to access this page."
        )

    restaurant = get_object_or_404(
        Restaurant,
        owner=request.user
    )

    menu_item = get_object_or_404(
        MenuItem,
        pk=pk,
        category__restaurant=restaurant
    )

    if request.method == 'POST':

        form = MenuItemForm(
            request.POST,
            request.FILES,
            instance=menu_item
        )

        form.fields['category'].queryset = Category.objects.filter(
            restaurant=restaurant
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Food item updated successfully!'
            )

            return redirect('menu_item_list')

    else:
        form = MenuItemForm(instance=menu_item)

        form.fields['category'].queryset = Category.objects.filter(
            restaurant=restaurant
        )

    return render(
        request,
        'menus/menu_item_form.html',
        {
            'form': form,
            'title': 'Edit Food Item'
        }
    )

# ==========================================
# DELETE MENU ITEM
# ==========================================

@login_required
def menu_item_delete(request, pk):

    if request.user.role != 'RESTAURANT_ADMIN':
     raise PermissionDenied(
        "You are not authorized to access this page."
    )

    restaurant = get_object_or_404(
        Restaurant,
        owner=request.user
    )

    menu_item = get_object_or_404(
        MenuItem,
        pk=pk,
        category__restaurant=restaurant
    )

    if request.method == 'POST':

        menu_item.delete()

        messages.success(
            request,
            'Food item deleted successfully!'
        )

    return redirect('menu_item_list')