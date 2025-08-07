from flask import Flask, render_template, request, session
from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, SubmitField
from expert_system import ConstructionAdvisor  # Изменили импорт
import logging

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['TEMPLATES_AUTO_RELOAD'] = True

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Форма для консультации
class ConsultationForm(FlaskForm):
    building_type = SelectField('Тип здания', choices=[
        ('жилое', 'Жилое здание'), 
        ('промышленное', 'Промышленное'),
        ('коммерческое', 'Коммерческое')
    ])
    climate_zone = SelectField('Климатическая зона', choices=[
        ('умеренная', 'Умеренная'), 
        ('холодная', 'Холодная'),
        ('влажная', 'Влажная')
    ])
    budget = SelectField('Бюджет', choices=[
        ('низкий', 'Низкий'), 
        ('средний', 'Средний'),
        ('высокий', 'Высокий')
    ])
    special_requirements = StringField('Особые требования')
    submit = SubmitField('Получить рекомендации')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/consultation', methods=['GET', 'POST'])
def consultation():
    form = ConsultationForm()
    if form.validate_on_submit():
        try:
            user_data = {
                'building_type': form.building_type.data,
                'climate_zone': form.climate_zone.data,
                'budget': form.budget.data,
                'special_requirements': form.special_requirements.data
            }
            
            # Сохраняем данные пользователя
            session['user_data'] = user_data
            
            logger.info("Starting consultation process")
            advisor = ConstructionAdvisor()
            results = advisor.get_recommendations(user_data)
            logger.info(f"Generated {len(results)} recommendations")
            
            return render_template('result.html', results=results, user_data=user_data)
        
        except Exception as e:
            logger.exception("Error during consultation")
            flash('Произошла ошибка при обработке запроса. Пожалуйста, попробуйте снова.', 'danger')
            return redirect(url_for('consultation'))
    
    return render_template('consultation.html', form=form)

if __name__ == '__main__':
    app.run(debug=True)