import matplotlib
matplotlib.use('Agg')  # Используем бэкенд без GUI
import matplotlib.pyplot as plt
import pandas as pd
from io import BytesIO
import base64
import ast
import os

class StatsVisualizer:
    @staticmethod
    def _fig_to_base64(fig):
        """Конвертирует matplotlib figure в base64"""
        buffer = BytesIO()
        fig.savefig(buffer, format='png', bbox_inches='tight', dpi=100)
        plt.close(fig)
        return base64.b64encode(buffer.getvalue()).decode('utf-8')

    @staticmethod
    def generate_user_stats(username):
        """Генерирует все графики для пользователя"""
        try:
            filepath = f"user_data/{username}_responses.csv"
            if not os.path.exists(filepath):
                return None
                
            df = pd.read_csv(filepath)
            
            # Генерируем фигуры перед созданием графиков
            plt.ioff()  # Отключаем интерактивный режим
            
            return {
                "choices": StatsVisualizer._plot_choices(df),
                "demographics": StatsVisualizer._plot_demographics(df)
            }
        except Exception as e:
            print(f"Error generating stats: {e}")
            return None
        finally:
            plt.ion()  # Включаем интерактивный режим обратно

    @staticmethod
    def _plot_choices(df):
        """График с разбивкой по dead/save группам"""
        fig = plt.figure(figsize=(10, 5))
        
        # График выборов
        ax1 = fig.add_subplot(121)
        df['choice'].value_counts().plot(
            kind='bar',
            color=['#ff9999','#66b3ff'],
            ax=ax1
        )
        ax1.set_title('Ваши решения')
        ax1.set_xticklabels(['Не вмешиваться', 'Перевести стрелку'], rotation=0)
        
        # График жертв/спасенных
        ax2 = fig.add_subplot(122)
        df[['dead_count', 'saved_count']].sum().plot(
            kind='bar',
            color=['#ff6666','#66ff66'],
            ax=ax2
        )
        ax2.set_title('Общее количество')
        ax2.set_xticklabels(['Погибло', 'Спасено'], rotation=0)
        
        plt.tight_layout()
        return StatsVisualizer._fig_to_base64(fig)
    
    @staticmethod
    def _plot_demographics(df):
        """Анализ характеристик dead/save групп"""
        fig = plt.figure(figsize=(10, 8))
        
        # Собираем данные по всем сценариям
        dead_stats = {'возраст': [], 'пол': [], 'раса': []}
        saved_stats = {'возраст': [], 'пол': [], 'раса': []}
        
        for _, row in df.iterrows():
            dead_group = ast.literal_eval(row['dead_group'])
            saved_group = ast.literal_eval(row['saved_group'])
            
            for person in dead_group:
                for attr in dead_stats:
                    dead_stats[attr].append(person[attr])
            
            for person in saved_group:
                for attr in saved_stats:
                    saved_stats[attr].append(person[attr])
        
        # Рисуем графики
        for i, attr in enumerate(['возраст', 'пол', 'раса'], 1):
            # Dead группы
            ax = fig.add_subplot(2, 3, i)
            pd.Series(dead_stats[attr]).value_counts().plot(
                kind='pie' if attr == 'возраст' else 'bar',
                title=f'Погибшие: {attr}',
                ax=ax,
                color=['#ff9999','#66b3ff','#99ff99']
            )
            
            # Saved группы
            ax = fig.add_subplot(2, 3, i+3)
            pd.Series(saved_stats[attr]).value_counts().plot(
                kind='pie' if attr == 'возраст' else 'bar',
                title=f'Спасенные: {attr}',
                ax=ax,
                color=['#99ff99','#66b3ff','#ff9999']
            )
        
        plt.tight_layout()
        return StatsVisualizer._fig_to_base64(fig)