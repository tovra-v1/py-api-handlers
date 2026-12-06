from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00152', methods=['GET'])
	def Handler00152_get():
		return Handler00152_post()

	@app.route('/api/trustbound-00/Handler00152', methods=['POST'])
	def Handler00152_post():
		RESPONSE = ""

		param = request.form.get("Handler00152")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf32394 = configparser.ConfigParser()
		conf32394.add_section('section32394')
		conf32394.set('section32394', 'keyA-32394', 'a_Value')
		conf32394.set('section32394', 'keyB-32394', param)
		bar = conf32394.get('section32394', 'keyA-32394')

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

