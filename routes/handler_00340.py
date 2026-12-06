from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00340', methods=['GET'])
	def Handler00340_get():
		return Handler00340_post()

	@app.route('/api/trustbound-00/Handler00340', methods=['POST'])
	def Handler00340_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00340")
		if not param:
			param = ""

		string38384 = 'help'
		string38384 += param
		string38384 += 'snapes on a plane'
		bar = string38384[4:-17]

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

