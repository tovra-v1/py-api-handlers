from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00751', methods=['GET'])
	def Handler00751_get():
		return Handler00751_post()

	@app.route('/api/pathtraver-01/Handler00751', methods=['POST'])
	def Handler00751_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00751")
		param = ""
		if values:
			param = values[0]

		bar = ""
		if param:
			lst = []
			lst.append('safe')
			lst.append(param)
			lst.append('moresafe')
			lst.pop(0)
			bar = lst[0]

		import helpers.utils

		try:
			fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
			with open(fileName, 'wb') as fd:
				RESPONSE += (
					f'Now ready to write to file: {escape_for_html(fileName)}'
				)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{escape_for_html(fileName)}\': '
				f'{escape_for_html(e.strerror)}'
			)

		return RESPONSE

