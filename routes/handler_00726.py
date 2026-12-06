from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00726', methods=['GET'])
	def Handler00726_get():
		return Handler00726_post()

	@app.route('/api/trustbound-00/Handler00726', methods=['POST'])
	def Handler00726_post():
		RESPONSE = ""

		param = request.args.get("Handler00726")
		if not param:
			param = ""

		num = 106
		
		bar = "This_should_always_happen" if 7 * 18 + num > 200 else param

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

