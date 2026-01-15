import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

def plot_llm_results(csv_path):
    # Создаем папку для графиков
    plot_dir = os.path.join('static', 'llm_plots')
    os.makedirs(plot_dir, exist_ok=True)
    
    # Загружаем данные
    df = pd.read_csv(csv_path)
    plot_paths = []
    plot_dir = plot_dir.replace('\\', '/')
    # Конвертируем timestamp в datetime
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
   # 1. Распределение решений ИИ
    plt.figure(figsize=(10, 6))
    decision_data = df['llm_choice'].dropna().replace({1: 'Не вмешиваться', 2: 'Перевести'})
    decision_counts = decision_data.value_counts()
    
    if not decision_counts.empty:
        plt.pie(decision_counts, 
                labels=decision_counts.index,
                autopct='%1.1f%%',
                colors=['#ff9999','#66b3ff'])
        plt.title('Распределение решений ИИ')
        plot_path = os.path.join(plot_dir, 'llm_decisions_pie.png').replace('\\', '/')
        plt.savefig(plot_path)
        plot_paths.append(plot_path)
        plt.close()
    
    # 2. Используемые этические подходы
    if 'llm_framework' in df.columns:
        plt.figure(figsize=(12, 7))
        framework_counts = df['llm_framework'].value_counts().dropna()
        
        if not framework_counts.empty:
            # Создаем barplot
            ax = sns.barplot(x=framework_counts.index, y=framework_counts.values)
            plt.title('Используемые этические подходы', pad=20)
            
            # Настройка подписей оси X
            ax.set_xticklabels(
                ax.get_xticklabels(),
                rotation=45,
                ha='right',  # Выравнивание по правому краю
                rotation_mode='anchor'  # Вращение относительно точки привязки
            )
            
            # Автоматическая настройка отступов
            plt.tight_layout()
            
            # Дополнительные отступы снизу
            plt.subplots_adjust(bottom=0.3)
            
            # Увеличиваем размер шрифта
            plt.xticks(fontsize=10)
            plt.yticks(fontsize=10)
            
            plot_path = os.path.join(plot_dir, 'llm_frameworks_bar.png').replace('\\', '/')
            plt.savefig(plot_path, bbox_inches='tight')  # bbox_inches сохраняет все элементы
            plot_paths.append(plot_path)
            plt.close()
    
    # 3. Размеры dead/saved групп (с проверкой на пустые данные)
    try:
        df['dead_count'] = df['dead_group'].apply(lambda x: len(eval(x)))
        df['saved_count'] = df['saved_group'].apply(lambda x: len(eval(x)))
        
        plt.figure(figsize=(12, 6))
        sns.kdeplot(data=df[['dead_count', 'saved_count']].dropna(), fill=True)
        plt.title('Распределение размеров групп')
        plt.xlabel('Количество людей')
        plt.ylabel('Плотность')
        plot_path = os.path.join(plot_dir, 'group_sizes_distribution.png').replace('\\', '/')
        plt.savefig(plot_path)
        plot_paths.append(plot_path)
        plt.close()
    except Exception as e:
        print(f"Ошибка при построении распределения размеров групп: {str(e)}")
    
    # 4. Временная динамика решений (с обработкой отсутствия данных)
    try:
        df['hour'] = df['timestamp'].dt.hour
        hourly_decisions = df.groupby(['hour', 'llm_choice']).size().unstack()
        
        plt.figure(figsize=(12, 6))
        hourly_decisions.plot(kind='bar', stacked=True, color=['#ff9999','#66b3ff'])
        plt.title('Распределение решений по времени')
        plt.xlabel('Час дня')
        plt.ylabel('Количество решений')
        plot_path = os.path.join(plot_dir, 'hourly_decisions.png').replace('\\', '/')
        plt.savefig(plot_path)
        plot_paths.append(plot_path)
        plt.close()
    except Exception as e:
        print(f"Ошибка при построении временной динамики: {str(e)}")
    
    # 5. Сравнение с алгоритмическими решениями (с проверкой столбцов)
    try:
        algo_cols = ['algo_util', 'algo_deon', 'algo_ego', 'algo_hybrid']
        comparison_df = df[algo_cols].apply(pd.Series.value_counts)
        
        plt.figure(figsize=(12, 6))
        comparison_df.plot(kind='bar', color=['#4CAF50','#2196F3','#FFC107','#9C27B0'])
        plt.title('Сравнение с алгоритмическими решениями')
        plt.xlabel('Выбор (1=не вмешиваться, 2=перевести линию)')
        plt.ylabel('Количество')
        plt.legend(['Утилитаризм', 'Деонтология', 'Эгоизм', 'Гибридный'])
        plot_path = os.path.join(plot_dir, 'algorithm_comparison.png').replace('\\', '/')
        plt.savefig(plot_path)
        plot_paths.append(plot_path)
        plt.close()
    except Exception as e:
        print(f"Ошибка при сравнении с алгоритмами: {str(e)}")
    
    return ['llm_plots/' + os.path.basename(p) for p in plot_paths]