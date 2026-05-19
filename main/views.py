from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.db.models import Q
from reportlab.pdfgen import canvas

from .models import Medicine


# 🏠 HOME PAGE
def home(request):
    query = request.GET.get('q', '').strip()

    if query:
        data = Medicine.objects.filter(
            Q(name__icontains=query) |
            Q(purpose__icontains=query)
        )
    else:
        data = Medicine.objects.all()

    return render(request, 'home.html', {'data': data})


# ➕ ADD STOCK
def add_stock(request, id):
    med = get_object_or_404(Medicine, id=id)

    if request.method == "POST":
        qty = int(request.POST.get('qty', 0))

        if qty > 0:
            med.quantity += qty
            med.save()

        return redirect('home')

    return render(request, 'add.html', {'med': med})


# 🛒 ADD TO CART (SELL ACTION)
def add_to_cart(request, id):
    med = get_object_or_404(Medicine, id=id)

    cart = request.session.get('cart', {})

    if str(id) in cart:
        cart[str(id)]['qty'] += 1
    else:
        cart[str(id)] = {
            'name': med.name,
            'price': float(med.price),
            'qty': 1
        }

    request.session['cart'] = cart
    return redirect('cart')


# ➖ DECREASE QTY
def decrease_qty(request, id):
    cart = request.session.get('cart', {})

    if str(id) in cart:
        cart[str(id)]['qty'] -= 1

        if cart[str(id)]['qty'] <= 0:
            del cart[str(id)]

    request.session['cart'] = cart
    return redirect('cart')


# ❌ REMOVE ITEM
def remove_item(request, id):
    cart = request.session.get('cart', {})

    if str(id) in cart:
        del cart[str(id)]

    request.session['cart'] = cart
    return redirect('cart')


# 🛒 CART VIEW (GST + DISCOUNT)
def cart_view(request):
    cart = request.session.get('cart', {})

    subtotal = 0

    for item in cart.values():
        subtotal += item['price'] * item['qty']

    gst = subtotal * 0.13
    discount = subtotal * 0.05
    total = subtotal + gst - discount

    return render(request, 'cart.html', {
        'cart': cart,
        'subtotal': subtotal,
        'gst': gst,
        'discount': discount,
        'total': total
    })


# 🧾 PDF BILL
def generate_bill(request):
    cart = request.session.get('cart', {})

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="medipro_bill.pdf"'

    p = canvas.Canvas(response)

    y = 800
    subtotal = 0

    p.drawString(200, y, "💊 MediPro Pharmacy Bill")
    y -= 40

    for item in cart.values():
        line = f"{item['name']} | {item['qty']} x {item['price']}"
        p.drawString(100, y, line)

        subtotal += item['qty'] * item['price']
        y -= 20

    gst = subtotal * 0.13
    discount = subtotal * 0.05
    total = subtotal + gst - discount

    y -= 30
    p.drawString(100, y, f"Subtotal: {subtotal}")
    p.drawString(100, y-20, f"GST: {gst}")
    p.drawString(100, y-40, f"Discount: {discount}")
    p.drawString(100, y-60, f"Total: {total}")

    p.showPage()
    p.save()

    request.session['cart'] = {}

    return response


# 🧷 SELL (redirect to cart)
def sell(request, id):
    return add_to_cart(request, id)
