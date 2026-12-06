from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00888', methods=['GET'])
	def Handler00888_get():
		return Handler00888_post()

	@app.route('/api/trustbound-00/Handler00888', methods=['POST'])
	def Handler00888_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00888")
		if not param:
			param = ""

		superstring = f'74377{param}abcd'
		bar = superstring[len('74377'):len(superstring)-5]

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

