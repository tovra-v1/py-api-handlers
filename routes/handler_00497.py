from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00497', methods=['GET'])
	def Handler00497_get():
		return Handler00497_post()

	@app.route('/api/trustbound-00/Handler00497', methods=['POST'])
	def Handler00497_post():
		RESPONSE = ""

		param = request.headers.get("Handler00497")
		if not param:
		    param = ""

		map36357 = {}
		map36357['keyA-36357'] = 'a-Value'
		map36357['keyB-36357'] = param
		map36357['keyC'] = 'another-Value'
		bar = map36357['keyB-36357']

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

