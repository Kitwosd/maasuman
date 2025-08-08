from django.shortcuts import render
from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404, redirect
from django.shortcuts import render,HttpResponse, HttpResponseRedirect,redirect,get_object_or_404
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from account.models import User
from django.contrib import messages
from django.contrib import auth
from django.contrib.auth import authenticate, login, logout
from . decorators import *
from django.views.generic.base import View
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.template.loader import get_template
# from xhtml2pdf import pisa
from django.utils.decorators import method_decorator
from orders.forms import PaymentMetodForm
#404 error handling
def custom_404_view(request, exception):
    return render(request, 'app2/error.html')


def login(request):
    try:
        if request.user.is_authenticated:
            return render(request,'app2/index.html')

        if request.method =="POST":
            email = request.POST['useremail']
            print("email:",email)
            password = request.POST['password']
            user_obj = User.objects.filter(email= email)
            if not user_obj.exists():
                messages.warning(request,"Invalid username...")
                return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
                
            
            user_obj = authenticate(email=email, password=password)
            if user_obj and user_obj.is_admin or user_obj.is_delivery_agent:
                auth.login(request, user_obj)
                return redirect('app2:index')
            
            messages.warning(request,'Inavlid Password')
            return redirect('app2:login')
            
        return render(request,'app2/login.html')
            

    except Exception as e:
        print(e)
        messages.warning(request,'something wrong...')
        return redirect('app2:login')




@login_required
def userlogout(request):
    auth.logout(request)
    messages.info(request,"logout successfully..")
    return redirect('app2:login')

# Create your views here.

@login_required
def index(request):
    agent=User.objects.filter(is_delivery_agent=True)# Filter orders with delivery agents

    order= None
    if request.user.is_admin:
        order = Order.objects.all().order_by("-id")
        prod = Order.objects.all().order_by("-id")[0:8]

    else:
        order =Order.objects.exclude(order_status='pending').order_by("-id")
        prod =Order.objects.filter(order_status='delivered',agent=request.user.id).order_by("-id")[0:8]

    
    return render(request, 'app2/index.html',{ 'orders':prod,'orders1' : order[0:8],'agent':agent })

def privacy(request):
    return render(request, 'app2/Privacy_policy.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from django.views import View
from .forms import *  # Make sure to import the appropriate ProductForm from your application
from .models import *  # Import your Product model


@method_decorator(superuser_required,name='dispatch')
@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class ProductView(View):
    template_name = 'app2/create_Product.html'

    def get_instance(self, id):
        try:
            return Product.objects.get(pk=id)
        except Product.DoesNotExist as e:
            return None

    def get(self, request, id=None):
        instance = self.get_instance(id)
        form = ProductForm(instance=instance)
        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)

    def post(self, request, id=None):
        instance = self.get_instance(id)
        form = ProductForm(request.POST, request.FILES, instance=instance)

        if form.is_valid():
            form.save()
            if instance:  # Edit operation
                messages.success(request, 'Product edited successfully.')
                return redirect('app2:edit_Product', id=instance.product_id)
            else:  # Add operation
                messages.success(request, 'Product added successfully.')
                return redirect('app2:add_Product')
        else:
            messages.warning(request, 'Form is not valid. Please correct the errors.')

        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)

@method_decorator(superuser_required, name='dispatch')
@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class ProductListView(View):
    template_name = 'app2/Product.html'
    paginate_by = 10

    def get(self, request):
        prod = Product.objects.all()
        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)
        return render(request, self.template_name, {'details': prod_page})
    
@method_decorator(superuser_required, name='dispatch')
@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class ProductDeleteView(View):
    template_name = 'app2/Product.html'

    def get(self, request, id):
        record = get_object_or_404(Product, product_id=id)
        return render(request, self.template_name, {'details': record})

    def post(self, request, id):
        record = get_object_or_404(Product, product_id=id)
        record.delete()
        messages.success(request, 'Product deleted successfully.')

        return redirect('app2:Product')
    


@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class SliderView(View):
    template_name = 'app2/create_Slider.html'

    def get_instance(self, id):
        try:
            return Slider.objects.get(pk=id)
        except Slider.DoesNotExist as e:
            return None

    def get(self, request, id=None):
        instance = self.get_instance(id)
        form = SliderForm(instance=instance)
        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)

    def post(self, request, id=None):
        instance = self.get_instance(id)
        form = SliderForm(request.POST, request.FILES, instance=instance)

        if form.is_valid():
            form.save()
            if instance:  # Edit operation
                messages.success(request, 'Slider edited successfully.')
                return redirect('app2:edit_Slider', id=instance.id)
            else:  # Add operation
                messages.success(request, 'Slider added successfully.')
                return redirect('app2:add_Slider')
        else:
            messages.warning(request, 'Form is not valid. Please correct the errors.')

        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)

@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class SliderListView(View):
    template_name = 'app2/Slider.html'
    paginate_by = 10

    def get(self, request):
        prod = Slider.objects.all()
        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)
        return render(request, self.template_name, {'details': prod_page})
    
@method_decorator(login_required, name='dispatch')   
class SliderDeleteView(View):
    template_name = 'app2/Slider.html'

    def get(self, request, id):
        record = get_object_or_404(Slider, id=id)
        return render(request, self.template_name, {'details': record})

    def post(self, request, id):
        record = get_object_or_404(Slider, id=id)
        record.delete()
        messages.success(request, 'Slider deleted successfully.')

        return redirect('app2:Slider')
    
    
    


@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class CategoryView(View):
    template_name = 'app2/create_Category.html'

    def get_instance(self, id):
        try:
            return Category.objects.get(pk=id)
        except Category.DoesNotExist as e:
            return None

    def get(self, request, id=None):
        instance = self.get_instance(id)
        form = CategoryForm(instance=instance)
        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)

    def post(self, request, id=None):
        instance = self.get_instance(id)
        form = CategoryForm(request.POST, request.FILES, instance=instance)

        if form.is_valid():
            form.save()
            if instance:  # Edit operation
                messages.success(request, 'Category edited successfully.')
                return redirect('app2:edit_Category', id=instance.category_id)
            else:  # Add operation
                messages.success(request, 'Category added successfully.')
                return redirect('app2:add_Category')
        else:
            messages.warning(request, 'Form is not valid. Please correct the errors.')

        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)

@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class CategoryListView(View):
    template_name = 'app2/Category.html'
    paginate_by = 10

    def get(self, request):
        prod = Category.objects.all()
        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)
        return render(request, self.template_name, {'details': prod_page})
    
@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class CategoryDeleteView(View):
    template_name = 'app2/Category.html'

    def get(self, request, id):
        record = get_object_or_404(Category, category_id=id)
        return render(request, self.template_name, {'details': record})

    def post(self, request, id):
        record = get_object_or_404(Category, category_id=id)
        record.delete()
        messages.success(request, 'Category deleted successfully.')

        return redirect('app2:Category')
    
    
    
    
@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class DeliveryAgentView(View):
    template_name = 'app2/create_DeliveryAgent.html'

    def get_instance(self, id):
        try:
            return User.objects.get(pk=id)
        except User.DoesNotExist as e:
            return None

    def get(self, request, id=None):
        instance = self.get_instance(id)
        form = DeliveryAgentForm(instance=instance)
        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)

    def post(self, request, id=None):
        instance = self.get_instance(id)
        form = DeliveryAgentForm(request.POST, request.FILES, instance=instance)

        if form.is_valid():
            agent=form.save(commit=False)
            agent.is_delivery_agent=True
            agent.save()
            if instance:  # Edit operation
                messages.success(request, 'DeliveryAgent edited successfully.')
                return redirect('app2:edit_DeliveryAgent', id=instance.id)
            else:  # Add operation
                messages.success(request, 'DeliveryAgent added successfully.')
                return redirect('app2:add_DeliveryAgent')
        else:
            messages.warning(request, 'Email is already taken . Please correct the errors.')

        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)
    
    
@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class WholesellerView(View):
    template_name = 'app2/create_Wholeseller.html'

    def get_instance(self, id):
        try:
            user = User.objects.get(pk=id)
            return user
        except User.DoesNotExist as e:
            return None
        
    def get_whole_seller(self,id):
        try:
            user =User.objects.get(pk=id)
            whole_seller_data=user.wholeseller
            return whole_seller_data
        except WholesellerData.DoesNotExist as e:
            return None

    def get(self, request, id=None):
        instance = self.get_instance(id)
        whole_seller_intance = self.get_whole_seller(instance.id) if instance and instance.id else None
        form = WholesellerForm(instance=instance)
        wholeseller_from=WholesellerDataForm()
        context = {'form': form,'wholeseller_from':wholeseller_from ,'instance': instance,'whole_seller_intance':whole_seller_intance}
        return render(request, self.template_name, context)

    def post(self, request, id=None):
        instance = User.objects.get(id=id) if id else None  # Adjust this based on your actual model
        whole_seller_data = self.get_whole_seller(instance.id) if instance and instance.id else None

        form = WholesellerForm(request.POST, instance=instance)
        wholeseller_data_form = WholesellerDataForm(request.POST, request.FILES, instance=whole_seller_data)

        if form.is_valid():
            agent = form.save(commit=False)
            agent.is_wholeseller = True
            agent.save()
            if wholeseller_data_form.is_valid():
                wholeseller_data = wholeseller_data_form.save(commit=False)
                wholeseller_data.user = agent
                wholeseller_data.save()

                if instance:  # Edit operation
                    messages.success(request, 'Wholeseller edited successfully.')
                    return redirect('app2:edit_Wholeseller', id=instance.id)
                else:  # Add operation
                    messages.success(request, 'Wholeseller added successfully.')
                    return redirect('app2:add_Wholeseller')
            else:
                return HttpResponse(wholeseller_data_form.errors)
        else:
            messages.warning(request, 'Email is already taken. Please correct the errors.')

        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)

    
    

@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class DeliveryAgentListView(View):
    template_name = 'app2/DeliveryAgent.html'
    paginate_by = 10

    def get(self, request):
        prod = User.objects.filter(is_delivery_agent=True)
        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)
        return render(request, self.template_name, {'details': prod_page})


@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class UserListView(View):
    template_name = 'app2/User.html'
    paginate_by = 10

    def get(self, request):
        prod = User.objects.filter(is_user=True)
        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)
        return render(request, self.template_name, {'details': prod_page})
    
    
@method_decorator(login_required, name='dispatch')
class UserDeleteView(View):
    template_name = 'app2/User.html'

    def get(self, request, id):
        record = get_object_or_404(User, id=id)
        return render(request, self.template_name, {'details': record})

    def post(self, request, id):
        record = get_object_or_404(User, id=id)
        record.delete()
        messages.success(request, 'User deleted successfully.')

        return redirect('app2:User')

@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')    
class WholesellerListView(View):
    template_name = 'app2/Wholeseller.html'
    paginate_by = 10

    def get(self, request):
        prod = User.objects.filter(is_wholeseller=True)
        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)
        return render(request, self.template_name, {'details': prod_page})
    
    
@method_decorator(login_required, name='dispatch')
class WholesellerDeleteView(View):
    template_name = 'app2/Wholeseller.html'

    def get(self, request, id):
        record = get_object_or_404(User, id=id)
        return render(request, self.template_name, {'details': record})

    def post(self, request, id):
        record = get_object_or_404(User, id=id)
        record.delete()
        messages.success(request, 'Wholeseller deleted successfully.')

        return redirect('app2:Wholeseller')
    
    

@method_decorator(login_required, name='dispatch')    
class DeliveryAgentDeleteView(View):
    template_name = 'app2/DeliveryAgent.html'

    def get(self, request, id):
        record = get_object_or_404(User, id=id)
        return render(request, self.template_name, {'details': record})

    def post(self, request, id):
        record = get_object_or_404(User, id=id)
        record.delete()
        messages.success(request, 'DeliveryAgent deleted successfully.')

        return redirect('app2:DeliveryAgent')
    

@method_decorator(login_required, name='dispatch')
class active_order_listListView(View):
    template_name = 'app2/active_order_list.html'
    paginate_by = 10

    def get(self, request):
        agent = User.objects.filter(is_delivery_agent=True)  # Filter orders with delivery agents

        user_search = request.GET.get('user_search')
        date_search = request.GET.get('date_search')

        if request.user.is_admin:
            prod = Order.objects.exclude(Q(order_status='delivered')).order_by('-id')
        else:
            prod = Order.objects.filter(agent=request.user).exclude(Q(order_status='pending') | Q(order_status='delivered'))

        # Apply user search filter if provided
        if user_search:
            prod = prod.filter(user__name__icontains=user_search)

        # Apply date search filter if provided
        if date_search:
            prod = prod.filter(created__date=date_search)

        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)

        return render(request, self.template_name, {'orders': prod_page, 'agent': agent})



@method_decorator(login_required, name='dispatch')
class order_listListView(View):
    template_name = 'app2/order_list.html'
    paginate_by = 10

    def get(self, request):
        agent = User.objects.filter(is_delivery_agent=True)  # Filter orders with delivery agents

        user_search = request.GET.get('user_search')
        date_search = request.GET.get('date_search')

        if request.user.is_admin:
            prod = Order.objects.filter(order_status='delivered')
        else:
            prod = Order.objects.filter(order_status='delivered', agent=request.user)

        # Apply user search filter if provided
        if user_search:
            prod = prod.filter(user__name__icontains=user_search)

        # Apply date search filter if provided
        if date_search:
            prod = prod.filter(created__date=date_search)

        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)

        return render(request, self.template_name, {'orders': prod_page, 'agent': agent})

@login_required
def update_active_order_list(request, id):
    orders = get_object_or_404(Order, id=id)
    orders1 = Order.objects.all() 
    agent=User.objects.filter(is_delivery_agent=True)# Filter orders with delivery agents
    if request.method == "POST":
        orders.order_status = request.POST['order_status']
        agent = request.POST['agent']
        print(User.objects.get(id=agent))
        delivery_agent=User.objects.get(id=agent)
        orders.agent=delivery_agent
        orders.save()
        return redirect('app2:active_order_list')
    
    return render(request, 'app2/active_order_list.html', {'agent': agent})



@login_required
def update_order_list(request, id):
    orders = get_object_or_404(Order, id=id)
    orders1 = Order.objects.all() 
    agent=User.objects.filter(is_delivery_agent=True)# Filter orders with delivery agents
    if request.method == "POST":
        orders.order_status = request.POST['order_status']
        agent = request.POST['agent']
        print(User.objects.get(id=agent))
        delivery_agent=User.objects.get(id=agent)
        orders.agent=delivery_agent
        orders.save()
        return redirect('app2:order_list')
    
    return render(request, 'app2/order_list.html', {'agent': agent})


@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class order_listDeleteView(View):
    template_name = 'app2/order_list.html'

    def get(self, request, id):
        record = get_object_or_404(Order, id=id)
        
        return render(request, self.template_name, {'orders': record})

    def post(self, request, id):
        record = get_object_or_404(Order, id=id)
        record.delete()
        messages.success(request, 'order_list deleted successfully.')

        return redirect('app2:order_list')
    




@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class activeorder_listDeleteView(View):
    template_name = 'app2/active_order_list.html'

    def get(self, request, id):
        record = get_object_or_404(Order, id=id)
        
        return render(request, self.template_name, {'orders': record})

    def post(self, request, id):
        record = get_object_or_404(Order, id=id)
        record.delete()
        messages.success(request, 'order_list deleted successfully.')

        return redirect('app2:active_order_list')
    
 

  
@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class UserHomeView(View):
    template_name = 'app2/create_UserHome.html'

    def get_instance(self, id):
        try:
            return UserHome.objects.get(pk=id)
        except UserHome.DoesNotExist as e:
            return None

    def get(self, request, id=None):
        instance = self.get_instance(id)
        form = UserHomeForm(instance=instance)
        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)

    def post(self, request, id=None):
        instance = self.get_instance(id)
        form = UserHomeForm(request.POST, request.FILES, instance=instance)

        if form.is_valid():
            form.save()
            if instance:  # Edit operation
                messages.success(request, 'UserHome edited successfully.')
                return redirect('app2:edit_UserHome', id=instance.id)
            else:  # Add operation
                messages.success(request, 'UserHome added successfully.')
                return redirect('app2:add_UserHome')
        else:
            messages.warning(request, 'Form is not valid. Please correct the errors.')

        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)

@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class UserHomeListView(View):
    template_name = 'app2/UserHome.html'
    paginate_by = 10

    def get(self, request):
        prod = UserHome.objects.all()
        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)
        return render(request, self.template_name, {'details': prod_page})
    
@method_decorator(login_required, name='dispatch') 
class UserHomeDeleteView(View):
    template_name = 'app2/UserHome.html'

    def get(self, request, id):
        record = get_object_or_404(UserHome, id=id)
        return render(request, self.template_name, {'details': record})

    def post(self, request, id):
        record = get_object_or_404(UserHome, id=id)
        record.delete()
        messages.success(request, 'UserHome deleted successfully.')

        return redirect('app2:UserHome')
    
    


@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class CartItemListView(View):
    template_name = 'app2/CartItem.html'
    paginate_by = 10

    def get(self, request):
        prod = CartItem.objects.all()
        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)
        return render(request, self.template_name, {'details': prod_page})
    
    
@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class WishListItemListView(View):
    template_name = 'app2/WishListItem.html'
    paginate_by = 10

    def get(self, request):
        prod = WishListItem.objects.all()
        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)
        return render(request, self.template_name, {'details': prod_page})
    

    
@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class ShippingDetailsListView(View):
    template_name = 'app2/ShippingDetails.html'
    paginate_by = 10

    def get(self, request):
        prod = ShippingDetails.objects.all()
        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)
        return render(request, self.template_name, {'details': prod_page})
    
@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class ShippingDetailsDeleteView(View):
    template_name = 'app2/ShippingDetails.html'

    def get(self, request, id):
        record = get_object_or_404(ShippingDetails, id=id)
        return render(request, self.template_name, {'details': record})

    def post(self, request, id):
        record = get_object_or_404(ShippingDetails, id=id)
        record.delete()
        messages.success(request, 'ShippingDetails deleted successfully.')

        return redirect('app2:ShippingDetails')
    
    


@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            # update_session_auth_hash(request, user)  # Important to update the session after password change
            messages.success(request, 'Your password was successfully updated!')
            return redirect('app2:change_password')  # Redirect to the same view after successful password change
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PasswordChangeForm(request.user)
    
    return render(request, 'app2/change_password.html', {'form': form})


@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class ContactDetailView(View):
    template_name = 'app2/create_ContactDetail.html'

    def get_instance(self, id):
        try:
            return ContactDetail.objects.get(pk=id)
        except ContactDetail.DoesNotExist as e:
            return None

    def get(self, request, id=None):
        instance = self.get_instance(id)
        form = ContactDetailForm(instance=instance)
        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)

    def post(self, request, id=None):
        instance = self.get_instance(id)
        form = ContactDetailForm(request.POST, request.FILES, instance=instance)

        if form.is_valid():
            form.save()
            if instance:  # Edit operation
                messages.success(request, 'ContactDetail edited successfully.')
                return redirect('app2:edit_ContactDetail', id=instance.id)
            else:  # Add operation
                messages.success(request, 'ContactDetail added successfully.')
                return redirect('app2:ContactDetail')
        else:
            messages.warning(request, 'Form is not valid. Please correct the errors.')

        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)

@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class ContactDetailListView(View):
    template_name = 'app2/ContactDetail.html'
    paginate_by = 10

    def get(self, request):
        prod = ContactDetail.objects.all()
        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)
        return render(request, self.template_name, {'details': prod_page})
    
@method_decorator(login_required, name='dispatch')   
class ContactDetailDeleteView(View):
    template_name = 'app2/ContactDetail.html'

    def get(self, request, id):
        record = get_object_or_404(ContactDetail, id=id)
        return render(request, self.template_name, {'details': record})

    def post(self, request, id):
        record = get_object_or_404(ContactDetail, id=id)
        record.delete()
        messages.success(request, 'ContactDetail deleted successfully.')

        return redirect('app2:ContactDetail')
    
    

@login_required
def invoice(request, id):
    order = get_object_or_404(Order, id=id)
    shipping_details = order.shipping_details
    contactus = ContactDetail.objects.first()
    template_path = "app2/invoice.html"
    context = {'order': order, 'shipping_details': shipping_details, 'contact': contactus}

    if 'print_button' in request.GET:
        # Create a response object
        response = HttpResponse(content_type='application/pdf')
        
        # Set the Content-Disposition to attachment to make it downloadable
        response['Content-Disposition'] = 'attachment; filename=invoice.pdf'

        # Create a PDF object, using the response object as its "file."
        template = get_template(template_path)
        html = template.render(context)
        pdf_file = open("temp_file.pdf", "w+b")
        # pisa_status = pisa.CreatePDF(html, dest=pdf_file, encoding='utf-8')

        # if pisa_status.err:
        #     return HttpResponse('We had some errors <pre>' + html + '</pre>')

        pdf_file.seek(0)
        response.write(pdf_file.read())
        pdf_file.close()
        
        return response  # Return the response with the PDF for download
    
    else:
        return render(request,'app2/invoice.html', context)
    
    


@login_required
def OrderDetail(request, id):
    order = get_object_or_404(Order, id=id)
    shipping_details = order.shipping_details
    contactus = ContactDetail.objects.first()
    template_path = "app2/invoice.html"
    context = {'order': order, 'Shipping': shipping_details, 'contact': contactus}

  
    return render(request,'app2/orderDetail.html', context)
    

@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class PaymentMetodView(View):
    template_name = 'app2/create_qr.html'
    def get_instance(self, id):
        try:
            return PaymentMetod.objects.get(pk=id)
        except PaymentMetod.DoesNotExist as e:
            return None
    def get(self, request, id=None):
        instance = self.get_instance(id)
        form = PaymentMetodForm(instance=instance)
        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)
    def post(self, request, id=None):
        instance = self.get_instance(id)
        form = PaymentMetodForm(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            form.save()
            if instance:  # Edit operation
                messages.success(request, 'PaymentMetod edited successfully.')
                return redirect('app2:edit_PaymentMetod', id=instance.id)
            else:  # Add operation
                messages.success(request, 'PaymentMetod added successfully.')
                return redirect('app2:add_PaymentMetod')
        else:
            messages.warning(request, 'Form is not valid. Please correct the errors.')
        context = {'form': form, 'instance': instance}
        return render(request, self.template_name, context)
        
        
@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class PaymentMetodListView(View):
    template_name = 'app2/qr.html'
    paginate_by = 10
    def get(self, request):
        prod = PaymentMetod.objects.all()
        paginator = Paginator(prod, self.paginate_by)
        page_number = request.GET.get('page')
        prod_page = paginator.get_page(page_number)
        return render(request, self.template_name, {'details': prod_page})
        
        
@method_decorator(superuser_required,name='dispatch')
@method_decorator(login_required, name='dispatch')
class PaymentMetodDeleteView(View):
    template_name = 'app2/qr.html'
    def get(self, request, id):
        record = get_object_or_404(PaymentMetod, id=id)
        return render(request, self.template_name, {'details': record})
    def post(self, request, id):
        record = get_object_or_404(PaymentMetod, id=id)
        record.delete()
        messages.success(request, 'PaymentMetod deleted successfully.')
        return redirect('app2:PaymentMetod')




# def search_orders(request):
#     user_search = request.GET.get('user_search')
#     date_search = request.GET.get('date_search')

#     orders = Order.objects.all()

#     if user_search:
#         # Assuming the user field is a ForeignKey to a User model
#         orders = orders.filter(user__name__icontains=user_search)

#     if date_search:
#         orders = orders.filter(created__date=date_search)

#     context = {
#         'orders': orders,
#     }

#     return render(request, 'app2/order_list.html', context)




# @method_decorator(login_required, name='dispatch')
# class active_order_listListView(View):
#     template_name = 'app2/active_order_list.html'
#     paginate_by = 10


#     def get(self, request):
#         agent=User.objects.filter(is_delivery_agent=True)# Filter orders with delivery agents
       
#         prod= None
#         if request.user.is_admin:
#             prod = Order.objects.exclude( Q(order_status='delivered')).order_by('-id')
#             # Q(order_status='pending') |
#         else:
#             prod= Order.objects.filter(agent=request.user.id).exclude(Q(order_status='pending') | Q(order_status='delivered'))

#         paginator = Paginator(prod, self.paginate_by)
#         page_number = request.GET.get('page')
#         prod_page = paginator.get_page(page_number)
#         return render(request, self.template_name, {'orders': prod_page,'agent': agent})