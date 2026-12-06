from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00542', methods=['GET'])
	def Handler00542_get():
		return Handler00542_post()

	@app.route('/api/xpathi-01/Handler00542', methods=['POST'])
	def Handler00542_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00542")
		
		if headers:
			param = headers[0]

		map29056 = {}
		map29056['keyA-29056'] = 'a-Value'
		map29056['keyB-29056'] = param
		map29056['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map29056['keyB-29056']
		bar = map29056['keyA-29056']

		import lxml.etree
		import helpers.utils

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = f'/Employees/Employee[@emplid=\'{bar}\']'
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

