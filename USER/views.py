from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate
from django.db.models import Sum
from signup.models import signup_master
from USER.models import Transaction

# Create your views here.
def balance_details(request): 
    account_no=request.session.get('account_no') 
    ob=signup_master.objects.get(account_no=account_no) 
    obj=Transaction.objects.filter(account_no = ob)[::-1] 
    total_deposit = sum(item.amount for item in obj if item.type == 'Deposit') 
    return render(request,'balance_history.html', {'total_deposit':total_deposit,'data':obj,'data1':ob}) 



def current_balance(request):
    account_no = request.session.get('account_no') 
    ob = signup_master.objects.get(account_no=account_no) 
    obj = Transaction.objects.filter(account_no=ob)   
 
    total_deposit = sum(item.amount for item in obj if item.type =='Deposit') 
    total_withdraw = sum(item.amount for item in obj if item.type =='Withdraw') 
    current_balance=int(total_deposit-total_withdraw)
    return render(request, 'current_balance.html', {'data':obj,'balance':current_balance, 'total_deposit': total_deposit,"total_withdraw":total_withdraw,})




# def deposit_withdraw(request):
#     account_no=request.session.get('account_no')
#     ob=signup_master.objects.get(account_no=account_no)
#     if request.method=="POST":
#         amount=request.POST['amt']
#         print(request.POST)
#         if request.POST['TransactionType']=='Deposite':
#             type='Deposit'
#         else:
#             type='Withdraw'
#         obj=Transaction.objects.create(account_no=ob,amount=amount,type=type)
#         obj.save()
#         return render(request,'transaction.html',{'msg':f'{type} sucess'})
#     return render(request,"transaction.html")

def deposit_withdraw(request):
    account_no = request.session.get('account_no')

    # Handle missing account number in session
    if not account_no:
        return redirect('login')  # or some error page

    try:
        ob = signup_master.objects.get(account_no=account_no)
    except signup_master.DoesNotExist:
        return render(request, "transaction.html", {'msg': 'Account not found.'})

    if request.method == "POST":
        amount = request.POST.get('amt', '').strip()

        # Validate amount is numeric and positive
        if not amount.isdigit() or int(amount) <= 0:
            return render(request, 'transaction.html', {'msg': 'Enter a valid positive amount.'})

        transaction_type = request.POST.get('TransactionType', '').strip().lower()

        if transaction_type == 'deposit':
            type = 'Deposit'
        elif transaction_type == 'withdraw':
            type = 'Withdraw'
        else:
            return render(request, 'transaction.html', {'msg': 'Invalid transaction type.'})

        # Save transaction
        obj = Transaction.objects.create(account_no=ob, amount=amount, type=type)
        obj.save()

        return render(request, 'transaction.html', {'msg': f'{type} success'})
    
    return render(request, "transaction.html")



def userhome(request): 
    name=request.session.get('name') 
    account_no=request.session.get('account_no') 
    email=request.session.get("email") 
    mobile=request.session.get("mobile_no") 
     
    return render(request,'userhome.html', {'email':email,'mobile_no':mobile,'name':name,'account_no':account_no})


def current_balance(request):
    account_no = request.session.get('account_no')

    if not account_no:
        return render(request, 'error.html', {'message': 'You are not logged in!'})

    try:
        account = signup_master.objects.get(account_no=account_no)
    except signup_master.DoesNotExist:
        return render(request, 'error.html', {'message': 'Account not found!'})

    deposits = Transaction.objects.filter(account_no=account, type='Deposit').aggregate(total=Sum('amount'))['total'] or 0
    withdrawals = Transaction.objects.filter(account_no=account, type='Withdraw').aggregate(total=Sum('amount'))['total'] or 0

    balance = deposits - withdrawals

    context = {
        'balance': round(balance, 2),
        'total_deposit': round(deposits, 2),
        'total_withdraw': round(withdrawals, 2),
    }

    return render(request, 'current_balance.html', context)



def transfer_money(request):
    msg = None
    receiver_name = None

    account_no = request.session.get('account_no')

    if not account_no:
        return redirect('login')  # Or any error page

    user = signup_master.objects.get(account_no=account_no)

    # Calculate balance
    transactions = Transaction.objects.filter(account_no=user)
    total_deposit = sum(t.amount for t in transactions if t.type == 'Deposit')
    total_withdraw = sum(t.amount for t in transactions if t.type == 'Withdraw')
    current_balance = total_deposit - total_withdraw

    if request.method == 'POST':
        receiver_acc = request.POST['receiver_account']
        amount = float(request.POST['amount'])
        password = request.POST['password']

        if password != user.password:
            msg = "Incorrect password. Transfer failed."
        else:
            try:
                receiver = signup_master.objects.get(account_no=receiver_acc)
                receiver_name = receiver.user_name

                if current_balance < amount:
                    msg = "Insufficient balance."
                else:
                    # Withdraw from sender
                    Transaction.objects.create(
                        account_no=user,
                        amount=amount,
                        type='Withdraw'
                    )

                    # Deposit to receiver
                    Transaction.objects.create(
                        account_no=receiver,
                        amount=amount,
                        type='Deposit'
                    )

                    msg = f"₹{amount} transferred successfully to {receiver.user_name}!"

            except signup_master.DoesNotExist:
                msg = "Receiver account not found."

    context = {
        'msg': msg,
        'balance': round(current_balance, 2),
        'receiver_name': receiver_name
    }
    return render(request, 'transfer.html', context)



from django.http import JsonResponse

def get_receiver_name(request):
    acc_no = request.GET.get('account_number')
    try:
        receiver = signup_master.objects.get(account_no=acc_no)
        return JsonResponse({'name': receiver.user_name})
    except signup_master.DoesNotExist:
        return JsonResponse({'error': 'Account not found'}, status=404)
    




from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('home')  # or wherever you want to send after logout


from django.contrib import messages

def edit_profile(request):
    account_no = request.session.get('account_no')
    if not account_no:
        return redirect('login')

    try:
        profile = signup_master.objects.get(account_no=account_no)
    except signup_master.DoesNotExist:
        return render(request, 'error.html', {'message': 'Profile not found!'})

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        mobile = request.POST.get('mobile', '').strip()
        new_password = request.POST.get('password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()

        # Validation
        if not name or not email or not mobile:
            return render(request, 'edit_profile.html', {
                'profile': profile,
                'msg': 'All fields are required.'
            })

        if new_password:
            if new_password != confirm_password:
                return render(request, 'edit_profile.html', {
                    'profile': profile,
                    'msg': 'Passwords do not match.'
                })
            else:
                profile.password = new_password  # ⚠️ You may want to hash this in future

        # Save profile
        profile.user_name = name
        profile.email = email
        profile.mobile_no = mobile
        profile.save()

        return redirect('profile')

    return render(request, 'editprofile.html', {'profile': profile})




def profile_view(request):
    account_no = request.session.get('account_no')
    if not account_no:
        return redirect('login')  # or your custom login URL

    try:
        profile = signup_master.objects.get(account_no=account_no)
    except signup_master.DoesNotExist:
        profile = None

    return render(request, 'profile.html', {'profile': profile})





