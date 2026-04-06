from django.views import View
from django.http import JsonResponse
from products.models import Product


class ProductList(View):

    def get(self, request):
        products = Product.objects.all()

        # 🔍 filters (optional)
        category = request.GET.get('category')
        is_cold = request.GET.get('is_cold')

        if category:
            products = products.filter(category__iexact=category)

        if is_cold:
            products = products.filter(is_cold=is_cold.lower() == 'true')

        data = []

        for p in products:
            data.append({
                "id": p.id,
                "name": p.name,
                "price": p.price,
                "description": p.description,
                "category": p.category,
                "rating": p.rating,
                "is_cold": p.is_cold,

                # ✅ image URL
                "image": request.build_absolute_uri(p.image.url) if p.image else None
            })

        return JsonResponse(data, safe=False)