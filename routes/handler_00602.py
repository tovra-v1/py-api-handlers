from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00602', methods=['GET'])
	def Handler00602_get():
		return Handler00602_post()

	@app.route('/api/codeinj-00/Handler00602', methods=['POST'])
	def Handler00602_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00602")
		
		if headers:
			param = headers[0]

		import configparser
		
		bar = 'safe!'
		conf75466 = configparser.ConfigParser()
		conf75466.add_section('section75466')
		conf75466.set('section75466', 'keyA-75466', 'a_Value')
		conf75466.set('section75466', 'keyB-75466', param)
		bar = conf75466.get('section75466', 'keyA-75466')

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

