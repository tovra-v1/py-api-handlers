from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00439', methods=['GET'])
	def Handler00439_get():
		return Handler00439_post()

	@app.route('/api/pathtraver-00/Handler00439', methods=['POST'])
	def Handler00439_post():
		RESPONSE = ""

		param = request.headers.get("Handler00439")
		if not param:
		    param = ""

		string92030 = 'help'
		string92030 += param
		string92030 += 'snapes on a plane'
		bar = string92030[4:-17]

		import helpers.utils

		fileName = None
		fd = None

		try:
			fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
			fd = open(fileName, 'rb')
			RESPONSE += (
				f'The beginning of file: \'{escape_for_html(fileName)}\' is:\n\n'
				f'{escape_for_html(fd.read(1000).decode('utf-8'))}'
			)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{{escape_for_html(fileName)}}\': '
				f'{escape_for_html(e.strerror)}'
			)
		finally:
			try:
				if fd is not None:
					fd.close()
			except IOError:
				pass # "// we tried..."

		return RESPONSE

