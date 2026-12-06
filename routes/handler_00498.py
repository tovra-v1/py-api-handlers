from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00498', methods=['GET'])
	def Handler00498_get():
		return Handler00498_post()

	@app.route('/api/trustbound-00/Handler00498', methods=['POST'])
	def Handler00498_post():
		RESPONSE = ""

		param = request.headers.get("Handler00498")
		if not param:
		    param = ""

		bar = "alsosafe"
		if param:
			lst = []
			lst.append('safe')
			lst.append(param)
			lst.append('moresafe')
			lst.pop(0)
			bar = lst[1]

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

