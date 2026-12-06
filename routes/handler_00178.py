from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00178', methods=['GET'])
	def Handler00178_get():
		return Handler00178_post()

	@app.route('/api/pathtraver-00/Handler00178', methods=['POST'])
	def Handler00178_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00178")
		param = ""
		if values:
			param = values[0]

		string84331 = 'help'
		string84331 += param
		string84331 += 'snapes on a plane'
		bar = string84331[4:-17]

		import helpers.utils

		try:
			fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
			fd = open(fileName, 'wb')
			RESPONSE += (
				f'Now ready to write to file: {escape_for_html(fileName)}'
			)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{escape_for_html(fileName)}\': '
				f'{escape_for_html(e.strerror)}'
			)
		finally:
			try:
				if fd is not None:
					fd.close()
			except IOError:
				pass # "// we tried..."

		return RESPONSE

