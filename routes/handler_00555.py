from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00555', methods=['GET'])
	def Handler00555_get():
		return Handler00555_post()

	@app.route('/api/xpathi-01/Handler00555', methods=['POST'])
	def Handler00555_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00555")
		
		if headers:
			param = headers[0]

		string48298 = 'help'
		string48298 += param
		string48298 += 'snapes on a plane'
		bar = string48298[4:-17]

		import lxml.etree
		import helpers.utils
		import io

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			strIO = io.StringIO()
			strIO.write('/Employees/Employee[@emplid=\'')
			strIO.write(bar)
			strIO.write('\']')
			query = strIO.getvalue()

			nodes = root.xpath(query)
			node_strings = []
			for node in nodes:
				node_strings.append(' '.join([e.text for e in node]))

			RESPONSE += (
				f'Your XPATH query results are: <br>[ {', '.join(node_strings)} ]'
			)
		except:
			RESPONSE += (
				f'Error parsing XPath Query: \'{escape_for_html(query)}\''
			)

		return RESPONSE

