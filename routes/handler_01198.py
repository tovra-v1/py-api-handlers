from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-02/Handler01198', methods=['GET'])
	def Handler01198_get():
		return Handler01198_post()

	@app.route('/api/xpathi-02/Handler01198', methods=['POST'])
	def Handler01198_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler01198")
		
		if headers:
			param = headers[0]


		import lxml.etree
		import helpers.utils

		try:
			if '\'' in param:
				RESPONSE += (
					"Employee ID must not contain apostrophes"
				)
				return RESPONSE

			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = f'/Employees/Employee[@emplid=\'{param}\']'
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


