from flask import Flask, render_template_string

app = Flask(__name__)

# بيانات المحاضرات
PSYCHIATRY_DATA = [
    {"id": 1, "title": "Psychiatric assessment", "doctor": "د. علي الأكوع", "report": "https://t.me/September216thbatchpsychiatry/8", "recording": "https://t.me/September216thbatchpsychiatry/10?single", "material": "https://t.me/September216thbatchpsychiatry/12?single"},
    {"id": 2, "title": "Organic and substance disorders", "doctor": "د. علي الأكوع", "report": "https://t.me/September216thbatchpsychiatry/9", "recording": "https://t.me/September216thbatchpsychiatry/11?single", "material": "https://t.me/September216thbatchpsychiatry/14?single"},
    {"id": 3, "title": "Anxiety disorder", "doctor": "د. تسنيم القبيلي", "report": "https://t.me/September216thbatchpsychiatry/4", "recording": "https://t.me/September216thbatchpsychiatry/5?single", "material": "https://t.me/September216thbatchpsychiatry/7"},
    {"id": 4, "title": "Somatic disorders", "doctor": "د. تسنيم القبيلي", "report": "https://t.me/September216thbatchpsychiatry/39", "recording": "https://t.me/September216thbatchpsychiatry/40", "material": "https://t.me/September216thbatchpsychiatry/78"},
    {"id": 5, "title": "Schizophrenia and psychosis", "doctor": "د. فكري النائب", "report": "https://t.me/September216thbatchpsychiatry/24", "recording": "https://t.me/September216thbatchpsychiatry/31", "material": "https://t.me/September216thbatchpsychiatry/26?single"},
    {"id": 6, "title": "Mood disorders", "doctor": "د. فكري النائب", "report": "https://t.me/September216thbatchpsychiatry/32", "recording": "https://t.me/September216thbatchpsychiatry/35", "material": "https://t.me/September216thbatchpsychiatry/34?single"},
    {"id": 7, "title": "Sleep and Sexual disorders", "doctor": "د. فكري النائب", "report": "https://t.me/September216thbatchpsychiatry/18", "recording": "https://t.me/September216thbatchpsychiatry/22", "material": "https://t.me/September216thbatchpsychiatry/20?single"},
    {"id": 8, "title": "Personality disorders", "doctor": "د. فكري النائب", "report": "https://t.me/September216thbatchpsychiatry/18", "recording": "https://t.me/September216thbatchpsychiatry/22", "material": "https://t.me/September216thbatchpsychiatry/20?single"},
    {"id": 9, "title": "Child Psychiatry and Dissociative disorders", "doctor": "د. فكري النائب", "report": "https://t.me/September216thbatchpsychiatry/44", "recording": "https://t.me/September216thbatchpsychiatry/45", "material": "https://t.me/September216thbatchpsychiatry/47?single"},
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Psychiatry Index</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        body { font-family: 'Cairo', sans-serif; background-color: #f8fafc; }
        .lecture-card { transition: transform 0.2s; }
        .lecture-card:active { transform: scale(0.98); }
    </style>
</head>
<body class="pb-20">
    <!-- Header -->
    <div class="p-6 bg-white shadow-sm mb-4">
        <h1 class="text-2xl font-bold text-gray-800 text-center">فهرس محاضرات النفسية</h1>
        <p class="text-gray-500 text-sm text-center mt-1">اللجنة العلمية - الدفعة السادسة</p>
    </div>

    <!-- Search -->
    <div class="px-4 mb-6">
        <div class="relative">
            <input type="text" id="searchInput" placeholder="ابحث عن محاضرة..." 
                class="w-full p-4 pr-12 rounded-2xl border-none bg-white shadow-md focus:ring-2 focus:ring-orange-500 outline-none">
            <span class="absolute right-4 top-4 text-gray-400">🔍</span>
        </div>
    </div>

    <!-- Content -->
    <div id="lectureList" class="px-4 space-y-4">
        {% for item in data %}
        <div class="lecture-card bg-white rounded-[2rem] p-5 shadow-md border border-gray-100 flex flex-col relative overflow-hidden" data-title="{{ item.title }} {{ item.doctor }}">
            <div class="flex justify-between items-start mb-6">
                <div class="w-10 h-10 bg-orange-500 text-white rounded-xl flex items-center justify-center font-bold absolute left-0 top-0 rounded-tr-none rounded-bl-2xl">
                    {{ item.id }}
                </div>
                <div class="pr-2 mt-2">
                    <h3 class="font-bold text-lg text-gray-800">{{ item.title }}</h3>
                    <p class="text-sm text-gray-400">{{ item.doctor }}</p>
                </div>
            </div>

            <div class="grid grid-cols-4 gap-2">
                <a href="{{ item.material }}" target="_blank" class="flex flex-col items-center gap-2">
                    <div class="w-14 h-14 bg-blue-500 rounded-2xl flex items-center justify-center text-white shadow-lg">📚</div>
                    <span class="text-[11px] font-bold text-gray-700">الملزمة</span>
                </a>
                <a href="{{ item.recording }}" target="_blank" class="flex flex-col items-center gap-2">
                    <div class="w-14 h-14 bg-orange-500 rounded-2xl flex items-center justify-center text-white shadow-lg">🎙️</div>
                    <span class="text-[11px] font-bold text-gray-700">التسجيل</span>
                </a>
                <a href="{{ item.report }}" target="_blank" class="flex flex-col items-center gap-2">
                    <div class="w-14 h-14 bg-yellow-500 rounded-2xl flex items-center justify-center text-white shadow-lg">📄</div>
                    <span class="text-[11px] font-bold text-gray-700">التقرير</span>
                </a>
                <a href="{{ item.material }}" target="_blank" class="flex flex-col items-center gap-2">
                    <div class="w-14 h-14 bg-green-500 rounded-2xl flex items-center justify-center text-white shadow-lg">📑</div>
                    <span class="text-[11px] font-bold text-gray-700">التفريغات</span>
                </a>
            </div>
        </div>
        {% endfor %}
    </div>

    <!-- Navigation -->
    <div class="fixed bottom-0 left-0 right-0 bg-white border-t border-gray-100 p-4 flex justify-around items-center shadow-lg">
        <div class="flex flex-col items-center text-orange-500">
            <span>🏠</span>
            <span class="text-[10px] font-bold">الرئيسية</span>
        </div>
        <div class="flex flex-col items-center text-gray-400">
            <span>🔍</span>
            <span class="text-[10px] font-bold">البحث</span>
        </div>
        <div class="flex flex-col items-center text-gray-400">
            <span>👤</span>
            <span class="text-[10px] font-bold">اللجنة</span>
        </div>
    </div>

    <script>
        const searchInput = document.getElementById('searchInput');
        const cards = document.querySelectorAll('.lecture-card');

        searchInput.addEventListener('input', (e) => {
            const term = e.target.value.toLowerCase();
            cards.forEach(card => {
                const text = card.getAttribute('data-title').toLowerCase();
                card.style.display = text.includes(term) ? 'block' : 'none';
            });
        });
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE, data=PSYCHIATRY_DATA)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)