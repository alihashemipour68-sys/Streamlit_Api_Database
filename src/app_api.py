import requests

# تعریف پروکسی v2ray (دقیقاً مشابه پورت ربات تلگرامتان تنظیم کنید)
# PROXIES = {
#     'http': 'http://127.0.0.1:10808',
#     'https': 'http://127.0.0.1:10808'  # یا socks5h://127.0.0.1:10808
# }

PROXIES = {
    'http': 'http://10.232.225.170:8080',
    'https': 'http://10.232.225.170:8080'  # یا socks5h://127.0.0.1:10808
}


def get_movie_by_id(movie_id):
    url = f"https://moviesapi.ir/api/v1/movies/{movie_id}"
    
    try:
        # اضافه کردن proxies به درخواست
        response = requests.get(url, proxies=PROXIES, timeout=5)
        if response.status_code != 200:
            return '❌ فیلمی با این کد یافت نشد.'
        
        data = response.json()
        
        # ساخت یک متن مرتب برای ربات تلگرام
        text_result = (
            f"🎬 **Title:** {data.get('title')}\n"
            f"📅 **Year:** {data.get('year')}\n"
            f"🎥 **Director:** {data.get('director')}\n"
            f"🎭 **Actors:** {data.get('actors')}\n"
            f"⭐ **IMDb:** {data.get('imdb_rating')}"
        )
        return text_result
        
    except Exception as e:
        return f"❌ خطا در برقراری ارتباط با سرور فیلم: {e}"
    

def get_movie_by_name(movie_name):
    url = f"https://moviesapi.ir/api/v1/movies"
    my_dict = {'q': movie_name}
    
    try:
        # اضافه کردن proxies به درخواست
        response = requests.get(url, params=my_dict, proxies=PROXIES, timeout=5)
        if response.status_code != 200:
            return '❌ خطایی در سرور رخ داده است.'
        
        data = response.json()
        
        # بررسی اینکه آیا اصلاً فیلمی پیدا شده یا لیست خالی است
        if not data.get('data'):
            return '❌ فیلمی با این نام پیدا نشد!'
            
        movie = data['data'][0] # انتخاب اولین فیلم یافت شده
        
        # تبدیل لیست ژانرها به یک متن سرهم شده با کاما
        genres = ", ".join(movie.get('genres', []))
        
        # ساخت یک متن مرتب برای ربات تلگرام
        text_result = (
            f"🎬 **Title:** {movie.get('title')}\n"
            f"📅 **Year:** {movie.get('year')}\n"
            f"🌍 **Country:** {movie.get('country')}\n"
            f"🎭 **Genres:** {genres}\n"
            f"⭐ **IMDb Rating:** {movie.get('imdb_rating')}"
        )
        return text_result
        
    except Exception as e:
        return f"❌ خطا در اتصال: {e}"

    
if __name__ == '__main__':
    # تست کارکرد صحیح فایل به صورت مجزا
    movie_name = input("Enter movie name: ")
    result = get_movie_by_name(movie_name)
    print("\n--- Result ---")
    print(result)